"""Module 6: Missing Clause Detection."""
import json
from src.config import RULES_DIR

def detect_missing_clauses(clauses: list, document_type: str = "rent_agreement") -> list:
    """Check identified clause categories against required standard clauses."""
    path = RULES_DIR / "required_clauses.json"
    if not path.exists():
        return []
        
    with open(path, "r", encoding="utf-8") as f:
        requirements = json.load(f)
        
    expected_categories = requirements.get(document_type, [])
    found_categories = set(c.get("category", "Other") for c in clauses)
    
    missing = []
    for expected in expected_categories:
        if expected not in found_categories:
            missing.append({
                "type": "Missing Clause",
                "severity": "Medium",
                "category": expected,
                "reason": f"A standard '{expected}' clause appears to be missing.",
                "recommendation": f"Consider adding a specific clause regarding {expected.lower()}."
            })
            
    return missing