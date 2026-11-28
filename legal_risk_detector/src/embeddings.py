"""Generates semantic embeddings using Legal-BERT with a MiniLM fallback."""
import numpy as np
import torch
from transformers import AutoModel, AutoTokenizer

from src.config import EMBEDDING_MODEL, FALLBACK_EMBEDDING_MODEL

_tokenizer = None
_model = None
_model_name = None


def get_model():
    """Load the preferred legal embedding model and fall back gracefully."""
    global _tokenizer, _model, _model_name
    if _tokenizer is not None and _model is not None:
        return _tokenizer, _model

    for model_name in (EMBEDDING_MODEL, FALLBACK_EMBEDDING_MODEL):
        try:
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModel.from_pretrained(model_name)
            model.eval()
            _tokenizer = tokenizer
            _model = model
            _model_name = model_name
            return _tokenizer, _model
        except Exception:
            continue

    raise RuntimeError("Unable to load an embedding model for clause analysis.")


def embed(texts: list) -> np.ndarray:
    """Turn text into normalized embeddings for cosine similarity scoring."""
    if texts is None:
        return np.array([], dtype=np.float32)

    if isinstance(texts, str):
        texts = [texts]

    texts = [str(text).strip() for text in texts if text is not None]
    texts = [text for text in texts if text]
    if not texts:
        return np.array([], dtype=np.float32)

    tokenizer, model = get_model()
    inputs = tokenizer(texts, padding=True, truncation=True, return_tensors="pt", max_length=512)

    with torch.no_grad():
        outputs = model(**inputs)

    attention_mask = inputs["attention_mask"].unsqueeze(-1).expand(outputs.last_hidden_state.size()).float()
    summed = torch.sum(outputs.last_hidden_state * attention_mask, dim=1)
    mask_sum = torch.clamp(attention_mask.sum(dim=1), min=1e-9)
    embeddings = (summed / mask_sum).cpu().numpy()

    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    safe_norms = np.where(norms > 0, norms, 1.0)
    return embeddings / safe_norms


def cosine_matrix(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Calculate cosine similarity between two sets of normalized vectors."""
    if a.size == 0 or b.size == 0:
        return np.empty((len(a), len(b)), dtype=np.float32)
    return np.matmul(a, b.T)