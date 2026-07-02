
import fitz, pandas as pd

def extract_text(file):
    name=file.name.lower()
    if name.endswith(".txt"):
        return file.read().decode()
    if name.endswith(".csv"):
        df=pd.read_csv(file)
        return df.to_string()
    if name.endswith(".pdf"):
        data=file.read()
        doc=fitz.open(stream=data,filetype="pdf")
        return "\n".join(page.get_text() for page in doc)
    return ""
