"""Module 7: Potential Loophole Detection."""
import re

LOOPHOLE_PATTERNS = {
    "undefined_penalty": {
        "pattern": r"(shall be liable for damages|penalty to be decided|subject to penalty)",
        "issue": "Undefined penalty amount or calculation mechanism.",
        "severity": "High"
    },
    "one_sided_termination": {
        "pattern": r"(landlord may terminate without notice|sole discretion of the seller)",
        "issue": "One-sided termination right creates unfair leverage.",
        "severity": "Critical"
    },
    "unlimited_liability": {
        "pattern": r"(indemnify completely|hold harmless from any and all claims)",
        "issue": "Potential for unlimited financial liability.",
        "severity": "High"
    },
    "vague_dispute_resolution": {
        "pattern": r"(mutually agreed mechanism|resolved amicably)",
        "issue": "Lacks a binding legal mechanism (e.g., Arbitration) if amicable resolution fails.",
        "severity": "Medium"
    }
}

def detect_loopholes(clauses: list) -> list:
    """Scan clauses for contractual loopholes based on regex patterns."""
    loopholes = []
    
    for clause in clauses:
        text = clause["text"].lower()
        for loophole_type, details in LOOPHOLE_PATTERNS.items():
            if re.search(details["pattern"], text):
                loopholes.append({
                    "type": "Loophole",
                    "clause_number": clause["number"],
                    "issue": details["issue"],
                    "severity": details["severity"],
                    "recommendation": "Specify exact terms, limits, and mutual rights to close this loophole."
                })
    return loopholes
