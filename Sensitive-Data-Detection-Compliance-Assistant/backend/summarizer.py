
def summarize(text, findings, risk):
    return f"Risk Level: {risk}\nDetected categories: {', '.join(findings.keys()) if findings else 'None'}"
