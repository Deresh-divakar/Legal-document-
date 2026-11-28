"""Flask web application for the Legal Risk Detector."""
import os
import json
from pathlib import Path

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from src.pipeline import run_analysis
from src.config import DISCLAIMER

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}


@app.get("/")
def index():
    return render_template("index.html", disclaimer=DISCLAIMER)


@app.post("/analyze")
def analyze():
    uploaded_file = request.files.get("document")
    if uploaded_file is None or not uploaded_file.filename:
        return render_template(
            "index.html",
            disclaimer=DISCLAIMER,
            error="Choose a document before starting the analysis.",
        ), 400

    filename = secure_filename(uploaded_file.filename)
    if not filename or Path(filename).suffix.lower() not in ALLOWED_EXTENSIONS:
        return render_template(
            "index.html",
            disclaimer=DISCLAIMER,
            error="Upload a PDF, DOCX, or TXT document.",
        ), 400

    try:
        results = run_analysis(uploaded_file, filename)
    except ValueError as error:
        return render_template(
            "index.html",
            disclaimer=DISCLAIMER,
            error=str(error),
        ), 400
    except Exception:
        app.logger.exception("Document analysis failed")
        return render_template(
            "index.html",
            disclaimer=DISCLAIMER,
            error="The document could not be analyzed. Check the file and try again.",
        ), 500

    clause_texts = {
        str(clause["number"]): clause["text"] for clause in results["clauses"]
    }
    return render_template(
        "results.html",
        results=results,
        clause_texts=clause_texts,
        filename=filename,
        disclaimer=DISCLAIMER,
    )

@app.route('/model-performance')
def model_performance():
    """Renders the standalone model evaluation dashboard."""
    # Build path to the evaluation JSON file safely
    root_dir = Path(__file__).resolve().parent
    eval_file = root_dir / "static" / "evaluation" / "evaluation_results.json"
    
    if eval_file.exists():
        with open(eval_file, 'r') as f:
            metrics = json.load(f)
        return render_template('model_performance.html', metrics=metrics, eval_exists=True, disclaimer=DISCLAIMER)
    else:
        return render_template('model_performance.html', eval_exists=False, disclaimer=DISCLAIMER)

@app.errorhandler(413)
def file_too_large(_error):
    return render_template(
        "index.html",
        disclaimer=DISCLAIMER,
        error="The file is larger than the 25 MB upload limit.",
    ), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)