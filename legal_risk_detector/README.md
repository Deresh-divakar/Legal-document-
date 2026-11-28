# AI-Based Legal Document Risk Detection System

An academic prototype for analyzing Indian property agreements for potential risks, ambiguities, overlapping clauses, missing sections, and constitutional compliance concerns. It uses Flask for the web interface and the existing Python analysis pipeline for document processing.

## Project Structure

```text
app.py                  Flask routes and upload handling
templates/
   index.html            Document upload page
   results.html          Tabbed analysis dashboard
static/
   style.css             Responsive interface styles
src/                    Document analysis pipeline and detectors
data/rules/             Rules used by the detectors
models/                 Model artifacts
requirements.txt        Python dependencies
```

## Setup and Run

From the project root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m spacy download en_core_web_sm
python app.py
```

The requirements install includes Flask. To install Flask by itself in an existing environment, run:

```powershell
python -m pip install "Flask>=3.0,<4.0"
```

Open <http://127.0.0.1:5000> after the server starts. The first analysis may take longer while the Legal-BERT embedding model is downloaded.
## Notes

- Supported uploads: PDF, DOCX, and TXT, up to 25 MB.
- Scanned PDFs without selectable text are not processed with OCR.
- This academic prototype does not provide legal advice. Findings should be reviewed by a qualified legal professional.