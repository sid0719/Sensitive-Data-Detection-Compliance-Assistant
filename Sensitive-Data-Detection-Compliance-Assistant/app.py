
import streamlit as st
from backend.parser import extract_text
from backend.detector import detect_sensitive
from backend.classifier import classify_risk
from backend.summarizer import summarize

st.set_page_config(page_title="Sensitive Data Detection & Compliance Assistant")
st.title("Sensitive Data Detection & Compliance Assistant")
uploaded = st.file_uploader("Upload PDF/TXT/CSV", type=["pdf","txt","csv"])
if uploaded:
    text = extract_text(uploaded)
    findings = detect_sensitive(text)
    risk = classify_risk(findings)
    st.subheader("Detected Sensitive Data")
    st.json(findings)
    st.subheader("Risk")
    st.success(risk)
    st.subheader("Summary")
    st.write(summarize(text, findings, risk))
