"""Module 9: Explainable Risk Scoring."""
from src.config import RISK_WEIGHTS, RISK_LEVELS

def calculate_risk_score(ambiguities: list, contradictions: list, missing: list, compliance: list) -> dict:
    """Calculates a weighted risk score from 0-100 based on findings."""
    
    # Raw counts
    counts = {
        "ambiguity": len(ambiguities),
        "contradiction": len(contradictions),
        "missing_clauses": len(missing),
        "compliance": len(compliance)
    }
    
    # Calculate weighted penalty (max 100). Cap individual categories at 25 points.
    score = 0
    score += min(25, counts["ambiguity"] * 5) * RISK_WEIGHTS["ambiguity"]
    score += min(25, counts["contradiction"] * 10) * RISK_WEIGHTS["contradiction"]
    score += min(25, counts["missing_clauses"] * 5) * RISK_WEIGHTS["missing_clauses"]
    score += min(25, counts["compliance"] * 15) * RISK_WEIGHTS["compliance"]
    
    # Scale to 100
    final_score = min(100, int(score * 4)) # Multiplier to spread the score realistically
    
    # Determine risk level
    level = "Low"
    for threshold, lbl in RISK_LEVELS:
        if final_score <= threshold:
            level = lbl
            break
            
    return {
        "total_score": final_score,
        "risk_level": level,
        "breakdown": counts
    }