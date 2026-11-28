"""Training script to train a local classical ML classifier as an alternative to Zero-Shot."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
import joblib
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

def train_model():
    """Trains a TF-IDF + SVM model on dummy data for academic demonstration."""
    # Create sample dummy data (In a real scenario, load from a CSV)
    data = {
        "text": [
            "The tenant shall pay a rent of Rs. 10000 per month.",
            "The property is located at 123 Main St.",
            "Either party can terminate this agreement with 30 days notice.",
            "The landlord must maintain the exterior of the building.",
            "Any disputes will be resolved via arbitration in Delhi."
        ],
        "label": ["Rent", "Property description", "Termination", "Maintenance", "Dispute resolution"]
    }
    
    df = pd.DataFrame(data)
    
    print("Training TF-IDF + LinearSVC Pipeline...")
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(ngram_range=(1, 2))),
        ('clf', LinearSVC())
    ])
    
    pipeline.fit(df['text'], df['label'])
    
    MODELS_DIR.mkdir(exist_ok=True)
    model_path = MODELS_DIR / "clause_classifier.pkl"
    joblib.dump(pipeline, model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train_model()