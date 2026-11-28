"""Module 1b: split document text into numbered clauses."""
import re

# Matches clause starts like "1.", "1)", "Clause 4:", "ARTICLE 3."
CLAUSE_START = re.compile(
    r"^\s*(?:(?:clause|article|section)\s+)?(\d{1,2}(?:\.\d{1,2})?)[\.\):\-]\s+",
    re.IGNORECASE,
)


def segment_clauses(text: str, min_words: int = 5):
    """Return a list of dicts: {id, number, text}.

    Strategy: start a new clause whenever a line begins with a clause number.
    If the document has no numbering at all, fall back to paragraph splitting.
    """
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    clauses, current, current_no = [], [], None

    for line in lines:
        m = CLAUSE_START.match(line)
        if m:
            if current:
                clauses.append((current_no, " ".join(current)))
            current_no = m.group(1)
            current = [CLAUSE_START.sub("", line, count=1)]
        else:
            current.append(line)
    if current:
        clauses.append((current_no, " ".join(current)))

    # Fallback: no numbering found -> split on blank-line paragraphs
    if len(clauses) <= 1:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        clauses = [(None, p) for p in paragraphs]

    result = []
    for number, body in clauses:
        if len(body.split()) >= min_words:
            result.append({
                "id": len(result) + 1,
                "number": number or str(len(result) + 1),
                "text": body.strip(),
            })
    return result
