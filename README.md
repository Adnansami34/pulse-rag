# pulse-rag


An AI assistant that answers questions about medical PDF reports, with **citations to the exact source** for every answer. Built with Retrieval-Augmented Generation (RAG).

> ⚠️ Demo project only, not for diagnosis or clinical decisions. Uses synthetic (fake) patient data.

## Features

- 📄 **PDF ingestion**: extracts text from medical reports (lab reports, discharge summaries)
- ✂️ **Section-aware chunking**: splits reports by their own sections (Medications, Diagnosis, Lab Results…) instead of arbitrary lengths
- 🔍 **Semantic search**: finds relevant passages by meaning using vector embeddings
- 🔒 **Patient isolation**: searches are filtered by patient ID, so records never mix
- 📌 **Cited answers**: every fact links back to its source document and page
- 🚫 **No hallucination**: replies "I couldn't find this in the patient's records" when the answer isn't there

## Tech Stack

| Component | Tool |
|---|---|
| PDF parsing | PyMuPDF |
| Embeddings | sentence-transformers (BAAI/bge-small-en-v1.5) |
| Vector database | ChromaDB |
| LLM | Groq API (gpt-oss-120b) |
| UI | Streamlit |

## How It Works

```
PDF → extract text → split into sections → embed → store in ChromaDB
Question → find top matching chunks (for this patient) → LLM answers with citations
```

## Setup

**1. Clone the repo and create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux
pip install -r requirements.txt
```

**2. Get a free API key** from [console.groq.com](https://console.groq.com) and set it:
```bash
set GROQ_API_KEY=your_key_here          # Windows
export GROQ_API_KEY=your_key_here       # macOS/Linux
```

**3. Generate sample data and run**
```bash
python make_sample_pdfs.py
streamlit run app.py
```

**4. Use the app**: upload the PDFs from `sample_pdfs/`, click **Index documents**, and ask questions.

## Example Questions

- *What medications is the patient on?*
- *Does the patient have any allergies?*
- *What was the HbA1c in March?*
- *What is the patient's blood pressure?* → correctly answers that it's not in the records

## Project Structure

```
├── app.py                # Streamlit user interface
├── ingest.py             # PDF text extraction + section-aware chunking
├── store.py              # Embeddings + ChromaDB vector search
├── qa.py                 # Retrieval + LLM answering with citations
├── make_sample_pdfs.py   # Generates synthetic test reports
└── requirements.txt
```

## Future Improvements

- Hybrid search (semantic + BM25 keyword search)
- One-click patient history summary
- Chat with follow-up questions
- Lab value trend charts over time
- OCR support for scanned PDFs
- Evaluation set to measure answer accuracy

## Privacy Note

This demo sends questions and retrieved text to the Groq API. For real patient data, use a locally hosted LLM or a provider with proper healthcare data agreements.
