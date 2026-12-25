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

## Screenshots

### Agent Assist Dashboard
![CognitionFlow Dashboard](assets/dashboard.png)

### Audit Trail Logs
![Audit Trail](assets/audit_trail.png)

## Project Structure
```text
CognitionFlow/
├── assets/
│   ├── dashboard.png
│   └── audit_trail.png
├── backend/
│   ├── main.py          # FastAPI endpoints (orders, exceptions, audit logs)
│   ├── database.py      # SQLite connection and schema setup
│   └── rag_policy.py    # FAISS vector search & Gemini RAG pipeline
├── data/
│   └── company_policy.txt
├── ui/
│   └── app.py           # Streamlit Agent Assist dashboard
└── .gitignore
```

## How to Run Locally

### 1. Start the FastAPI Backend
```powershell
cd backend
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
uvicorn main:app --reload
```
API runs at `[http://127.0.0.1:8000](http://127.0.0.1:8000)` (Swagger docs at `/docs`).

### 2. Start the Streamlit Frontend
Open a second terminal:
```powershell
cd ui
streamlit run app.py
```
Dashboard opens at `http://localhost:8501`.

---

## Author & Connect with Me
**Sai Keerthana Yarraguntla**  
B.Tech Information Technology (2026) | Python & AI Developer  

- **GitHub:** [github.com/SaiKeerthana02](https://github.com/SaiKeerthana02)
- **LinkedIn:** [linkedin.com/in/Sai Keerthana Yarraguntla](https://www.linkedin.com/in/sai-keerthanayarraguntla)
- **Email:** saikeerthanayarraguntla@gmail.com
