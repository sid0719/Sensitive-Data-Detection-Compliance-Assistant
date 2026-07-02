# Sensitive Data Detection & Compliance Assistant

## Overview

The **Sensitive Data Detection & Compliance Assistant** is an AI-powered application that analyzes uploaded documents (PDF, TXT, and CSV) to identify confidential and personally identifiable information (PII). The system classifies the document based on the severity of detected sensitive data, generates compliance and security recommendations, and enables users to ask questions about the uploaded document using an AI-powered document question-answering pipeline.

This project demonstrates the use of Artificial Intelligence, Natural Language Processing (NLP), Retrieval-Augmented Generation (RAG), and rule-based detection techniques to improve organizational data security and compliance.

---

# Features

* Upload PDF, TXT, and CSV documents
* Detect sensitive information using Regex and NLP
* Identify:

  * Aadhaar Numbers
  * PAN Numbers
  * Email Addresses
  * Phone Numbers
  * Credit Card Numbers
  * API Keys
  * Passwords
  * Employee IDs
  * Confidential Business Information
* Classify document risk:

  * Low Risk
  * Medium Risk
  * High Risk
* Generate AI-powered compliance summary
* Suggest security remediation steps
* Ask questions about uploaded documents
* Streamlit-based interactive user interface

---

# Project Structure

```
Sensitive-Data-Detection-Compliance-Assistant/

├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
├── backend/
│   ├── parser.py
│   ├── detector.py
│   ├── classifier.py
│   ├── summarizer.py
│   ├── qa_engine.py
│   ├── rag.py
│   ├── compliance.py
│   └── utils.py
├── uploads/
├── vectorstore/
├── models/
├── sample_documents/
├── screenshots/
└── docs/
```

---

# Setup Instructions (Mandatory)

## 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/Sensitive-Data-Detection-Compliance-Assistant.git
cd Sensitive-Data-Detection-Compliance-Assistant
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Install the spaCy Language Model

```bash
python -m spacy download en_core_web_sm
```

## 5. (Optional) Configure AI API Key

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key
```

or

```
GEMINI_API_KEY=your_api_key
```

## 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

# Architecture Overview (Mandatory)

```
                    User

                      │
                      ▼

             Upload Document
          (PDF / TXT / CSV)

                      │
                      ▼

            Document Parser
      (PyMuPDF / Pandas / Text)

                      │
                      ▼

          Text Extraction Layer

                      │
                      ▼

 Sensitive Data Detection Engine
   • Regex Detection
   • NLP (spaCy NER)

                      │
                      ▼

        Risk Classification

                      │
          ┌───────────┴───────────┐
          ▼                       ▼

 AI Compliance Summary      Vector Embeddings

                              │
                              ▼

                         ChromaDB

                              │
                              ▼

                  Retrieval-Augmented
                   Generation (RAG)

                              │
                              ▼

                  Question Answering

                              │
                              ▼

                    Streamlit Dashboard
```

---

# AI/ML Approach Used (Mandatory)

The application combines deterministic detection methods with Artificial Intelligence to improve both accuracy and explainability.

## 1. Document Parsing

* PyMuPDF extracts text from PDF files.
* Pandas processes CSV files.
* TXT files are read directly.

## 2. Sensitive Data Detection

Regex patterns detect structured sensitive information such as:

* Aadhaar Numbers
* PAN Numbers
* Email Addresses
* Phone Numbers
* Credit Card Numbers
* API Keys
* Passwords

## 3. Natural Language Processing

spaCy Named Entity Recognition (NER) identifies entities such as:

* Person Names
* Organizations
* Locations
* Business-related information

## 4. Risk Classification

The system assigns a weighted score based on the quantity and severity of detected sensitive information.

Example scoring:

* Email = 1
* Phone Number = 1
* PAN = 4
* Aadhaar = 5
* Credit Card = 5
* Password = 6
* API Key = 7

Risk Levels:

* Low Risk
* Medium Risk
* High Risk

## 5. AI-Based Compliance Summary

An LLM (OpenAI GPT or Google Gemini) generates:

* Compliance observations
* Security concerns
* Suggested remediation steps
* Executive summary

## 6. Question Answering

The application supports document-based question answering using Retrieval-Augmented Generation (RAG):

* Text chunking
* Embedding generation
* ChromaDB vector storage
* Semantic retrieval
* AI-generated responses

---

# Challenges Faced (Mandatory)

During development, several technical challenges were encountered:

* Extracting text consistently across different document formats.
* Reducing false positives in regex-based detection.
* Handling scanned PDF files requiring OCR.
* Balancing detection accuracy with processing speed.
* Designing a transparent and explainable risk-scoring mechanism.
* Maintaining context while answering user questions from long documents.
* Efficiently processing large documents without excessive memory usage.

---

# Future Improvements (Mandatory)

The following enhancements are planned:

* OCR support for scanned PDFs using Tesseract.
* Automatic masking/redaction of detected sensitive information.
* Multi-document search and comparison.
* Compliance checks for GDPR, HIPAA, PCI DSS, ISO 27001, and SOC 2.
* Interactive analytics dashboard with visualizations.
* Role-based access control (RBAC).
* Audit logging and report generation.
* Cloud storage integration (AWS S3, Google Drive, SharePoint).
* Docker Compose and Kubernetes deployment.
* Fine-tuned domain-specific language models for higher detection accuracy.

---

# Technologies Used

* Python
* Streamlit
* Pandas
* PyMuPDF
* Regex
* spaCy
* Sentence Transformers
* ChromaDB
* OpenAI API / Google Gemini API
* Docker

---

# Working Prototype Deployment Link (Mandatory)

**Live Application**

```
https://<your-app-name>.streamlit.app
```

or

```
https://<your-app-name>.onrender.com
```

---

# GitHub Repository

```
https://github.com/<your-username>/Sensitive-Data-Detection-Compliance-Assistant
```

---

# Demo Video

```
https://youtu.be/<your-demo-video-id>
```

---

# Author

**Gudepu Siddartha**

B.Tech – Computer Science and Engineering (Artificial Intelligence & Machine Learning)

AI • Machine Learning • NLP • MLOps • Data Science
