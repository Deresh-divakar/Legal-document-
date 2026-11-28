"""Module 3: Clause Classification using Semantic Embeddings (Zero-Shot)."""
import numpy as np
from src.config import CATEGORIES
from src.embeddings import embed, cosine_matrix

# Cache category embeddings so we only compute them once
_category_embeddings = None

def get_category_embeddings():
    """Embed the category labels to create semantic prototypes."""
    global _category_embeddings
    if _category_embeddings is None:
        # We add contextual descriptions to the categories to improve embedding accuracy
        enhanced_categories = [ f"This clause is about {cat.lower()}" for cat in CATEGORIES ]
        _category_embeddings = embed(enhanced_categories)
    return _category_embeddings

def classify_clause(clause_text: str, threshold: float = 0.3) -> str:
    """
    Classify a clause by finding the closest category embedding.
    Returns 'Other' if no category matches above the confidence threshold.
    """
    if not clause_text.strip():
        return "Other"

    cat_embeds = get_category_embeddings()
    clause_embed = embed([clause_text])
    
    # Calculate cosine similarity between the clause and all categories
    similarities = cosine_matrix(clause_embed, cat_embeds)[0]
    
    best_idx = np.argmax(similarities)
    best_score = similarities[best_idx]
    
    if best_score >= threshold:
        return CATEGORIES[best_idx]
    return "Other"

def classify_all_clauses(clauses: list) -> list:
    """Batch processing for faster classification of the whole document."""
    if not clauses:
        return []
        
    texts = [c["text"] for c in clauses]
    clause_embeds = embed(texts)
    cat_embeds = get_category_embeddings()
    
    # Matrix of shape (num_clauses, num_categories)
    similarities = cosine_matrix(clause_embeds, cat_embeds)
    
    for i, clause in enumerate(clauses):
        best_idx = np.argmax(similarities[i])
        best_score = similarities[i][best_idx]
        
        # Assign category; fallback to "Other" if confidence is low
        clause["category"] = CATEGORIES[best_idx] if best_score >= 0.65 else "Other"
        clause["classification_confidence"] = float(best_score)
        
    return clauses