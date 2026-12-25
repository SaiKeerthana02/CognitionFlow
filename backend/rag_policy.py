import os
import faiss
import numpy as np
import google.generativeai as genai

POLICY_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "company_policy.txt")

def load_policy_chunks():
    if os.path.exists(POLICY_FILE):
        with open(POLICY_FILE, "r", encoding="utf-8") as f:
            text = f.read()
        chunks = [c.strip() for c in text.split("\n\n") if c.strip()]
        return chunks if chunks else [text]
    return [
        "OUT_OF_STOCK Policy: Offer immediate 100% refund or 5-day priority backorder + 10% goodwill coupon. Require manager approval."
    ]

def retrieve_relevant_policy(query: str, chunks: list) -> str:
    """
    Uses FAISS vector similarity search on Gemini embeddings to retrieve
    the most relevant policy chunk.
    """
    try:
        chunk_embeddings = []
        for chunk in chunks:
            emb = genai.embed_content(
                model="models/gemini-embedding-001",
                content=chunk
            )["embedding"]
            chunk_embeddings.append(emb)

        query_emb = genai.embed_content(
            model="models/gemini-embedding-001",
            content=query
        )["embedding"]

        matrix = np.array(chunk_embeddings, dtype="float32")
        index = faiss.IndexFlatL2(matrix.shape[1])
        index.add(matrix)

        q_vec = np.array([query_emb], dtype="float32")
        _, indices = index.search(q_vec, k=1)
        return chunks[indices[0][0]]
    except Exception as e:
        print("FAISS/EMBEDDING ERROR:", e)
        return "\n".join(chunks)

def generate_ai_recommendation(exception_type: str, product_name: str) -> str:
    chunks = load_policy_chunks()
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return (
            f"[Policy Match] {exception_type} for {product_name}. "
            "Action: Offer immediate 100% refund or 5-day priority backorder + 10% goodwill coupon. "
            "Manager approval required."
        )

    genai.configure(api_key=api_key)

    # Step 1: Retrieve relevant policy via FAISS RAG
    query = f"{exception_type} resolution policy for {product_name}"
    relevant_policy = retrieve_relevant_policy(query, chunks)

    # Step 2: Generate recommendation grounded in retrieved chunk
    model = genai.GenerativeModel("models/gemini-3.5-flash-lite")
    prompt = f"""
    You are an AI Operations Assistant. Based strictly on the retrieved company policy below,
    recommend the exact resolution in 2 short sentences for the exception.

    Retrieved Policy:
    {relevant_policy}

    Exception: {exception_type}
    Product: {product_name}
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print("GEMINI ERROR:", e)
        return (
            f"[Policy Fallback] {exception_type} for {product_name}. "
            "Offer 100% refund or 5-day backorder with manager approval."
        )
