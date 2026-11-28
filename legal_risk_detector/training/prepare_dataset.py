"""Extracts constitutional rules from the raw PDF into a JSON knowledge base."""
import pdfplumber
import json
import re
import sys
from pathlib import Path

# Define project paths
ROOT_DIR = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT_DIR / "data" / "raw" / "constitution.pdf"
JSON_PATH = ROOT_DIR / "data" / "rules" / "constitution_rules.json"

def extract_rules_from_pdf():
    """Reads constitution.pdf and extracts key articles for the rule engine."""
    if not PDF_PATH.exists():
        print(f"Error: Could not find {PDF_PATH}")
        print("Please place 'constitution.pdf' in the data/raw/ folder.")
        sys.exit(1)

    print("Reading constitution.pdf... This might take a minute.")
    
    full_text = ""
    # Extract text from the PDF page by page
    with pdfplumber.open(PDF_PATH) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

    # Regex patterns to locate specific legal articles relevant to contracts and property
    targets = {
        "Article 14": r"14\.\s*(.*?)(?=\n15\.)",
        "Article 19": r"19\.\s*(.*?)(?=\n20\.)",
        "Article 21": r"21\.\s*(.*?)(?=\n21A\.|22\.)",
        "Article 300A": r"300A\.\s*(.*?)(?=\nPART)"
    }

    rules = []
    for article, pattern in targets.items():
        match = re.search(pattern, full_text, re.IGNORECASE | re.DOTALL)
        if match:
            # Clean up line breaks and extra spaces
            clean_text = re.sub(r"\s+", " ", match.group(1)).strip()
            rules.append({
                "id": article.replace(" ", "-"),
                "source": f"Constitution of India, {article}",
                "text": clean_text,
                "category": "Constitutional Law"
            })
            print(f"Successfully extracted {article}.")
        else:
            print(f"Warning: Could not find exact text for {article}.")

    # Fallback mechanism if PDF formatting prevents clean regex extraction
    if len(rules) < 2:
        print("PDF formatting prevented clean extraction. Using reliable fallback rules.")
        rules = [
            {
                "id": "C-14",
                "source": "Constitution of India, Article 14",
                "text": "The State shall not deny to any person equality before the law or the equal protection of the laws within the territory of India.[cite: 34]",
                "category": "Equality/Fairness"
            },
            {
                "id": "C-21",
                "source": "Constitution of India, Article 21",
                "text": "No person shall be deprived of his life or personal liberty except according to procedure established by law.[cite: 38]",
                "category": "Liberty/Coercion"
            },
            {
                "id": "C-300A",
                "source": "Constitution of India, Article 300A",
                "text": "Persons not to be deprived of property save by authority of law.[cite: 22]",
                "category": "Property Rights"
            }
        ]

    # Ensure the target directory exists and save the file
    JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=4)
    
    print(f"Saved {len(rules)} rules to {JSON_PATH}")

if __name__ == "__main__":
    extract_rules_from_pdf()