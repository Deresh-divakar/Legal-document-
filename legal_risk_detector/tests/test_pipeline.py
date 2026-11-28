"""Basic PyTest suite to ensure pipeline components work."""
from src.clause_segmenter import segment_clauses
from src.ambiguity_detector import detect_ambiguities

def test_clause_segmenter():
    text = "1. First clause here.\n2. Second clause there."
    clauses = segment_clauses(text)
    assert len(clauses) == 2
    assert clauses[0]["number"] == "1"

def test_ambiguity_detector():
    # Will fail to find ambiguity
    clean_clause = "The tenant shall pay 1000 rupees on the 5th of every month."
    assert len(detect_ambiguities(clean_clause)) == 0

    # Will find ambiguity (requires ambiguity_terms.json to be populated)
    ambiguous_clause = "The tenant shall pay the rent as soon as possible."
    findings = detect_ambiguities(ambiguous_clause)
    assert len(findings) > 0