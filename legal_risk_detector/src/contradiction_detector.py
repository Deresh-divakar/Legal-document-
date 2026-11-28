"""Module 5: Contradiction Detection using semantic thresholds."""
import numpy as np
from src.embeddings import embed, cosine_matrix

def detect_contradictions(clauses: list, similarity_threshold: float = 0.96) -> list:
    """
    Finds pairs of clauses that are highly semantically similar but structurally distinct, 
    which often indicates conflicting obligations or redundant overlapping clauses.
    """
    if len(clauses) < 2:
        return []

    texts = [c["text"] for c in clauses]
    embeddings = embed(texts)
    
    # Compute similarity of every clause against every other clause
    sim_matrix = cosine_matrix(embeddings, embeddings)
    
    findings = []
    # Only check upper triangle to avoid duplicate pairs and self-comparisons
    for i in range(len(clauses)):
        for j in range(i + 1, len(clauses)):
            score = float(sim_matrix[i][j])
            
            # If two clauses are highly similar, they might be contradictory or dangerously redundant
            if score > similarity_threshold:
                findings.append({
                    "type": "Contradiction / Redundancy",
                    "severity": "High",
                    "clause_1": clauses[i]["number"],
                    "clause_2": clauses[j]["number"],
                    "similarity_score": round(score, 2),
                    "reason": "These clauses are highly similar and may contain conflicting obligations.",
                    "recommendation": "Consolidate into a single clear clause to prevent interpretive disputes."
                })
                
    return findings