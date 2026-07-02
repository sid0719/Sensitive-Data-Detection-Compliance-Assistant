
import re
PATTERNS={
"Emails":r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
"Phone":r"\b(?:\+91[- ]?)?[6-9]\d{9}\b",
"PAN":r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
"Aadhaar":r"\b\d{4}\s?\d{4}\s?\d{4}\b",
"CreditCard":r"\b(?:\d[ -]*?){13,16}\b",
"APIKey":r"(?i)(api[_-]?key\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,})",
"Password":r"(?i)(password\s*[:=]\s*\S+)"
}
def detect_sensitive(text):
    return {k:re.findall(v,text) for k,v in PATTERNS.items() if re.findall(v,text)}
