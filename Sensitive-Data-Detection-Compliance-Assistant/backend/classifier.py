
def classify_risk(findings):
    score=sum(len(v) for v in findings.values())
    if score>10:return "High Risk"
    if score>3:return "Medium Risk"
    return "Low Risk"
