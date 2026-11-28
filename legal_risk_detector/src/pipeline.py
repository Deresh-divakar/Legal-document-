"""Runs the entire AI pipeline end-to-end."""
from src.document_processor import extract_text
from src.clause_segmenter import segment_clauses
from src.ner import extract_entities
from src.classifier import classify_all_clauses
from src.ambiguity_detector import analyze_document_ambiguities
from src.contradiction_detector import detect_contradictions
from src.missing_clause_detector import detect_missing_clauses
from src.rule_engine import check_constitutional_compliance
from src.risk_scorer import calculate_risk_score

def run_analysis(file_obj, filename: str):
    """Executes all modules and aggregates the results."""
    
    # 1. Processing & Segmentation
    text = extract_text(file_obj, filename)
    clauses = segment_clauses(text)
    
    # 2. NER & Classification
    entities = extract_entities(text)
    clauses = classify_all_clauses(clauses)
    
    # 3. Risk Detectors
    ambiguities = analyze_document_ambiguities(clauses)
    contradictions = detect_contradictions(clauses)
    missing = detect_missing_clauses(clauses, "rent_agreement")
    
    compliance_risks = []
    for clause in clauses:
        risks = check_constitutional_compliance(clause["text"])
        if risks:
            compliance_risks.append({"clause": clause["number"], "findings": risks})
            
    # 4. Risk Scoring
    risk_profile = calculate_risk_score(ambiguities, contradictions, missing, compliance_risks)
    
    return {
        "clauses": clauses,
        "entities": entities,
        "ambiguities": ambiguities,
        "contradictions": contradictions,
        "missing_clauses": missing,
        "compliance_risks": compliance_risks,
        "risk_profile": risk_profile
    }