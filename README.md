# CognitionFlow: Cognitive Process Automation

An AI-powered Business Exception Detection and Resolution system built with **FastAPI**, **SQLite**, **FAISS (RAG)**, **Google Gemini API**, and **Streamlit**.

## Key Features
- **Automated Exception Detection:** Scans relational order and inventory data to identify paid out-of-stock orders.
- **RAG Policy Engine:** Uses FAISS vector search (`models/gemini-embedding-001`) to retrieve relevant clauses from `data/company_policy.txt`.
- **AI Recommendations:** Generates policy-grounded resolution suggestions via `models/gemini-3.5-flash-lite` with safe fallback handling.
- **Agent Assist Dashboard:** Streamlit UI with KPI metrics, a live order simulator, human-in-the-loop Approve/Reject workflows, and timestamped audit logging.

## Tech Stack
- **Backend:** Python, FastAPI, SQLite, Uvicorn
- **AI / RAG:** FAISS (`faiss-cpu`), Google Gemini API (`google-generativeai`), NumPy
- **Frontend:** Streamlit, Pandas, Requests

## Project Structure
```text
CognitionFlow/
├── backend/
│   ├── main.py          # FastAPI endpoints (orders, exceptions, audit logs)
│   ├── database.py      # SQLite connection and schema setup
│   └── rag_policy.py    # FAISS vector search & Gemini RAG pipeline
├── data/
│   └── company_policy.txt
├── ui/
│   └── app.py           # Streamlit Agent Assist dashboard
└── .gitignore
