"""Evaluation script to calculate precision, recall, and F1-score for the classifier."""
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
import joblib
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

def evaluate_model():
    """Evaluates the trained model on a test set."""
    model_path = MODELS_DIR / "clause_classifier.pkl"
    if not model_path.exists():
        print("Model not found. Run train_classifier.py first.")
        return

    model = joblib.load(model_path)
    
    # Dummy test set
    test_data = {
        "text": [
            "Rent is due on the 5th of every month.",
            "This agreement can be cancelled by giving one month notice."
        ],
        "true_label": ["Rent", "Termination"]
    }
    df_test = pd.DataFrame(test_data)
    
    predictions = model.predict(df_test['text'])
    
    print("Classification Report:")
    print(classification_report(df_test['true_label'], predictions))
    
    print("Confusion Matrix:")
    print(confusion_matrix(df_test['true_label'], predictions))

if __name__ == "__main__":
    evaluate_model()