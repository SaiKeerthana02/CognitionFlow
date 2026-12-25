# CognitionFlow: Cognitive Process Automation

An AI-powered retail Business Process Management (BPM) tool that automates exception detection, verifies internal company policies using Retrieval-Augmented Generation (RAG), and provides a human-in-the-loop approval dashboard with full audit trails.

**Live Demo:** [Launch CognitionFlow App](https://cognitionflow-hp4e25fwwxtz9ggfq9rznd.streamlit.app)  
**Backend API:** [FastAPI on Render](https://cognitionflow-1.onrender.com)

---

## Key Features
* **Automated Exception Detection:** Scans incoming orders and flags business exceptions (e.g., `OUT_OF_STOCK`).
* **AI Policy Verification (RAG):** Uses FAISS vector search and the Google Gemini API to retrieve internal policies and generate actionable resolution recommendations.
* **Human-in-the-Loop Workflow:** Enables agents to `Approve` or `Reject` AI-recommended actions directly from the dashboard.
* **Order Simulator & Audit Trail:** Includes a built-in test order creator and logs all actions in SQLite for full traceability.

## Tech Stack
* **Backend:** Python, FastAPI, Uvicorn, SQLite
* **AI / RAG Pipeline:** Google Gemini API, FAISS Vector Search
* **Frontend:** Streamlit, Pandas, Requests
* **Deployment:** Render (Backend API) + Streamlit Community Cloud (Frontend UI)

## Architecture
`User` → **Streamlit Dashboard** (`ui/app.py`) → **FastAPI Backend** (`backend/main.py`) → **SQLite DB + FAISS RAG + Gemini API**

## Running Locally
1. Clone the repository:
```bash
git clone [https://github.com/SaiKeerthana02/CognitionFlow.git](https://github.com/SaiKeerthana02/CognitionFlow.git)
cd CognitionFlow
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Set your Gemini API key:
```bash
export GEMINI_API_KEY="your_api_key_here"
```
4. Start the FastAPI backend:
```bash
cd backend && uvicorn main:app --reload
```
5. In a new terminal, start the Streamlit frontend:
```bash
streamlit run ui/app.py
```

---

## Connect With Me
* **GitHub:** [SaiKeerthana02](https://github.com/SaiKeerthana02)
* **Author:** Sai Keerthana Yarraguntla
* **Email:** saikeerthanayarraguntla@gmail.com
* **LinkedIn**:https://www.linkedin.com/in/sai-keerthanayarraguntla
