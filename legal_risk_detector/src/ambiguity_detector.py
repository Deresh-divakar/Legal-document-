"""Module 4: Ambiguity Detection."""
import json
import re
from pathlib import Path
from src.config import RULES_DIR

def load_ambiguity_rules():
    """Load the ambiguity terms dictionary."""
    path = RULES_DIR / "ambiguity_terms.json"
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def detect_ambiguities(clause_text: str) -> list:
    """
    Scan a clause for known ambiguous terms using regex word boundaries.
    Returns a list of dictionaries detailing the findings.
    """
    rules = load_ambiguity_rules()
    findings = []
    
    for term, reason in rules.items():
        # Use word boundaries (\b) to avoid partial matches (e.g., "etc." in "fetch")
        # re.escape ensures special characters like '.' are handled correctly
        pattern = r"\b" + re.escape(term) + r"\b"
        
        if re.search(pattern, clause_text, re.IGNORECASE):
            findings.append({
                "type": "Ambiguity",
                "term_found": term,
                "reason": reason,
                "severity": "Medium",
                "recommendation": f"Replace '{term}' with a specific, objective metric or timeframe."
            })
            
    return findings

def analyze_document_ambiguities(clauses: list) -> list:
    """Apply ambiguity detection to all clauses."""
    all_findings = []
    for clause in clauses:
        ambiguities = detect_ambiguities(clause["text"])
        if ambiguities:
            all_findings.append({
                "clause_id": clause["id"],
                "clause_number": clause["number"],
                "clause_text": clause["text"],
                "findings": ambiguities
            })
    return all_findings