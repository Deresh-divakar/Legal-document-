"""Module 2: Legal Named Entity Recognition using spaCy and Rule-based matching."""
import re
import spacy
from spacy.matcher import Matcher

# Load the lightweight English model. 
# NOTE: You must run `python -m spacy download en_core_web_sm` in your terminal first.
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Warning: spaCy model 'en_core_web_sm' not found. Please download it.")
    nlp = None

def extract_entities(text: str) -> dict:
    """Extract standard entities (Money, Dates, Persons) and legal roles."""
    entities = {
        "PERSONS": [],
        "ORG": [],
        "MONEY": [],
        "DATES": [],
        "ROLES": [],
        "LANDLORD_NAME": "",
        "TENANT_NAME": "",
    }

    if nlp is not None:
        doc = nlp(text)

        # 1. Standard NER (Transformer/Statistical based)
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                entities["PERSONS"].append(ent.text)
            elif ent.label_ == "ORG":
                entities["ORG"].append(ent.text)
            elif ent.label_ == "MONEY":
                entities["MONEY"].append(ent.text)
            elif ent.label_ == "DATE":
                entities["DATES"].append(ent.text)

        # 2. Rule-based Legal Role Extraction
        matcher = Matcher(nlp.vocab)

        # Define patterns for common legal roles in Indian property agreements
        role_patterns = [
            [{"LOWER": "landlord"}], [{"LOWER": "tenant"}],
            [{"LOWER": "lessor"}], [{"LOWER": "lessee"}],
            [{"LOWER": "buyer"}], [{"LOWER": "seller"}],
            [{"LOWER": "vendor"}], [{"LOWER": "vendee"}]
        ]
        matcher.add("LEGAL_ROLE", role_patterns)

        matches = matcher(doc)
        for match_id, start, end in matches:
            entities["ROLES"].append(doc[start:end].text.lower())

    # Match common party-name formats in agreement preambles.
    name_pattern = (
        r"(?:(?:Mr|Mrs|Ms|Dr)\.?\s+)?"
        r"(?P<name>[A-Z][A-Za-z.'-]*(?:\s+[A-Z][A-Za-z.'-]*){0,3})"
    )
    excluded_starts = {
        "this", "the", "between", "agreement", "lease", "rent", "hereinafter",
        "landlord", "tenant", "lessor", "lessee",
    }
    for key, role in (("LANDLORD_NAME", "landlord"), ("TENANT_NAME", "tenant")):
        patterns = (
            rf"(?=\b{name_pattern}\s*\(\s*(?i:{role})\s*\))",
            rf"(?=\b{name_pattern}\b(?:(?!\breferred\s+to\s+as\b)[^.;\n]){{0,120}}?\breferred\s+to\s+as\s*(?:the\s+)?['\"“]?(?i:{role})\b)",
        )
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                name = match.group("name").strip()
                if name.split()[0].lower() not in excluded_starts:
                    entities[key] = name
                    break
            if entities[key]:
                break

    amount_pattern = r"(?:\d{1,3}(?:,\d{2})*,\d{3}|\d{1,3}(?:,\d{3})+|\d+)(?:\.\d{1,2})?"
    currency_pattern = re.compile(
        rf"(?<!\w)(?:(?:Rs\.?|INR|Rupees?)\s*|\u20b9\s*){amount_pattern}(?:\s*/-)?"
        rf"|(?<!\w){amount_pattern}\s*(?:Rupees?|INR)\b",
        re.IGNORECASE,
    )
    entities["MONEY"].extend(match.group(0).strip() for match in currency_pattern.finditer(text))

    date_patterns = (
        r"\b(?:0?[1-9]|[12]\d|3[01])[-/.](?:0?[1-9]|1[0-2])[-/.](?:\d{2}|\d{4})\b",
        r"\b(?:0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th)?\s+day\s+of\s+[A-Za-z]+,?\s+\d{4}\b",
        r"\b(?:0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th)?\s+(?:of\s+)?[A-Za-z]{3,9},?\s+\d{4}\b",
        r"\b[A-Za-z]{3,9}\s+(?:0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th)?,?\s+\d{4}\b",
    )
    for pattern in date_patterns:
        entities["DATES"].extend(match.group(0).strip() for match in re.finditer(pattern, text, re.IGNORECASE))

    # Deduplicate lists
    for key in ("PERSONS", "ORG", "MONEY", "DATES", "ROLES"):
        entities[key] = list(dict.fromkeys(entities[key]))
        
    return entities