"""Central configuration: paths, model names, and risk weights."""
from pathlib import Path

# Folder paths (relative to the project root)
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RULES_DIR = DATA_DIR / "rules"
PROCESSED_DIR = DATA_DIR / "processed"
MODELS_DIR = ROOT / "models"

# Pretrained model used for legal clause embeddings. Legal-BERT is preferred
# because it is trained on legal corpora; the MiniLM fallback keeps the project
# functional in environments where the legal model is unavailable.
LEGAL_BERT_MODEL = "nlpaueb/legal-bert-base-uncased"
FALLBACK_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_MODEL = LEGAL_BERT_MODEL

# The 17 clause categories used by the classifier
CATEGORIES = [
    "Payment", "Property description", "Ownership", "Possession",
    "Registration", "Termination", "Penalty", "Maintenance", "Rent",
    "Security deposit", "Dispute resolution", "Liability", "Indemnity",
    "Force majeure", "Confidentiality", "Governing law", "Other",
]

# Risk score weights (must add up to 1.0)
RISK_WEIGHTS = {
    "ambiguity": 0.15,
    "contradiction": 0.25,
    "missing_clauses": 0.15,
    "unfairness": 0.20,
    "compliance": 0.25,
}

# Score -> label thresholds
RISK_LEVELS = [(25, "Low"), (50, "Medium"), (75, "High"), (101, "Critical")]

DISCLAIMER = (
    "This system is an academic AI research prototype and does not provide "
    "legal advice. Findings indicate potential contractual risk only and "
    "should be reviewed by a qualified legal professional."
)
