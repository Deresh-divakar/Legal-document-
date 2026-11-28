"""Generates a downloadable text summary of the risk analysis."""

def generate_markdown_report(results: dict, filename: str) -> str:
    """Format the analysis results into a clean markdown string."""
    report = [f"# Legal Risk Analysis Report: {filename}\n"]
    
    # Overview
    score = results["risk_profile"]["total_score"]
    level = results["risk_profile"]["risk_level"]
    report.append(f"## Overall Risk Level: {level} (Score: {score}/100)\n")
    
    # Constitution Risks
    if results["compliance_risks"]:
        report.append("## 🛑 Critical Compliance & Constitutional Risks")
        for cr in results["compliance_risks"]:
            for f in cr["findings"]:
                report.append(f"- **Clause {cr['clause']}**: {f['finding']} - {f['reason']}")
        report.append("\n")
        
    # Ambiguities
    if results["ambiguities"]:
        report.append("## ⚠️ Ambiguities")
        for amb in results["ambiguities"]:
            for f in amb["findings"]:
                report.append(f"- **Clause {amb['clause_number']}**: Found '{f['term_found']}'. {f['reason']}")
        report.append("\n")
        
    # Contradictions
    if results["contradictions"]:
        report.append("## 🔄 Contradictions & Redundancies")
        for cont in results["contradictions"]:
            report.append(f"- Clauses **{cont['clause_1']}** and **{cont['clause_2']}** are highly similar ({cont['similarity_score']}). {cont['reason']}")
        report.append("\n")
        
    # Missing Clauses
    if results["missing_clauses"]:
        report.append("## ❓ Missing Standard Clauses")
        for miss in results["missing_clauses"]:
            report.append(f"- **{miss['category']}**: {miss['reason']}")
            
    report.append("\n---\n*Disclaimer: This is an AI-generated academic prototype report and does not constitute legal advice.*")
    return "\n".join(report)