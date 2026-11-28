"""Module 8: Legal Rule Engine cross-referencing the Constitution."""
import json
import numpy as np
from pathlib import Path
from src.config import RULES_DIR
from src.embeddings import embed, cosine_matrix

_knowledge_base = None
_kb_embeddings = None

def load_knowledge_base():
    """Load the constitutional rules and pre-compute their embeddings."""
    global _knowledge_base, _kb_embeddings
    if _knowledge_base is None:
        path = RULES_DIR / "constitution_rules.json"
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                _knowledge_base = json.load(f)
            # Embed the text of the constitutional rules
            texts = [rule["text"] for rule in _knowledge_base]
            _kb_embeddings = embed(texts)
        else:
            _knowledge_base, _kb_embeddings = [], np.array([])
            
    return _knowledge_base, _kb_embeddings

def check_constitutional_compliance(clause_text: str, threshold: float = 0.90) -> list:
    """
    Check if a clause conceptually violates or heavily overlaps with 
    constitutional protections, indicating a severe compliance risk.
    """
    kb, kb_embeds = load_knowledge_base()
    if not kb:
        return []
        
    clause_embed = embed([clause_text])
    similarities = cosine_matrix(clause_embed, kb_embeds)[0]
    
    findings = []
    for idx, score in enumerate(similarities):
        if score > threshold:
            rule = kb[idx]
            findings.append({
                "type": "Compliance Risk",
                "severity": "Critical",
                "finding": f"Potential conflict with {rule['source']}",
                "reason": f"Clause semantically intersects with constitutional protection: '{rule['text']}'",
                "recommendation": "A qualified lawyer must verify this clause against statutory and constitutional law."
            })
    return findings