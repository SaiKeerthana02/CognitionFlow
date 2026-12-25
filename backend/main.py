from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection, init_db
from rag_policy import generate_ai_recommendation

app = FastAPI(title="CognitionFlow API", version="1.0")

# Ensure DB is initialized when server starts
init_db()

class NewOrder(BaseModel):
    customer_name: str
    product_name: str
    payment_status: str = "PAID"
    order_status: str = "PROCESSING"

@app.get("/")
def home():
    return {"message": "CognitionFlow Backend is Running!"}

@app.get("/orders")
def get_orders():
    conn = get_connection()
    orders = conn.execute("SELECT * FROM orders").fetchall()
    conn.close()
    return [dict(row) for row in orders]

@app.post("/orders")
def create_order(order: NewOrder):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO orders (customer_name, product_name, payment_status, order_status)
        VALUES (?, ?, ?, ?)
    """, (order.customer_name, order.product_name, order.payment_status, order.order_status))
    order_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return {"message": "Order created successfully", "order_id": order_id}

@app.get("/exceptions")
def get_exceptions():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM exceptions").fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/exceptions/detect")
def detect_exceptions():
    """
    Finds orders that are PAID and PROCESSING, but inventory stock is 0.
    Uses rag_policy.py to generate the AI recommendation.
    """
    conn = get_connection()
    cursor = conn.cursor()

    problem_orders = cursor.execute("""
        SELECT o.id, o.customer_name, o.product_name
        FROM orders o
        JOIN inventory i ON o.product_name = i.product_name
        WHERE o.payment_status = 'PAID'
          AND o.order_status = 'PROCESSING'
          AND i.stock_count = 0
    """).fetchall()

    detected = []
    for order in problem_orders:
        existing = cursor.execute(
            "SELECT id FROM exceptions WHERE order_id = ?", (order["id"],)
        ).fetchone()

        if not existing:
            recommendation = generate_ai_recommendation("OUT_OF_STOCK", order["product_name"])
            cursor.execute("""
                INSERT INTO exceptions (order_id, exception_type, ai_recommendation, status)
                VALUES (?, 'OUT_OF_STOCK', ?, 'PENDING')
            """, (order["id"], recommendation))
            exc_id = cursor.lastrowid

            cursor.execute("""
                INSERT INTO audit_logs (exception_id, action)
                VALUES (?, 'EXCEPTION_DETECTED')
            """, (exc_id,))
            detected.append({"exception_id": exc_id, "order_id": order["id"]})

    conn.commit()
    conn.close()
    return {"message": f"{len(detected)} new exception(s) detected", "detected": detected}

@app.post("/exceptions/{exception_id}/approve")
def approve_exception(exception_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    exc = cursor.execute("SELECT * FROM exceptions WHERE id = ?", (exception_id,)).fetchone()
    if not exc:
        conn.close()
        raise HTTPException(status_code=404, detail="Exception not found")

    if exc["status"] != "PENDING":
        conn.close()
        return {"message": f"Exception already {exc['status']}"}

    cursor.execute("UPDATE exceptions SET status = 'APPROVED' WHERE id = ?", (exception_id,))
    cursor.execute("UPDATE orders SET order_status = 'RESOLVED_BACKORDERED' WHERE id = ?", (exc["order_id"],))
    cursor.execute("INSERT INTO audit_logs (exception_id, action) VALUES (?, 'MANAGER_APPROVED')", (exception_id,))

    conn.commit()
    conn.close()
    return {"message": f"Exception {exception_id} approved and order updated!"}

@app.post("/exceptions/{exception_id}/reject")
def reject_exception(exception_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    exc = cursor.execute("SELECT * FROM exceptions WHERE id = ?", (exception_id,)).fetchone()
    if not exc:
        conn.close()
        raise HTTPException(status_code=404, detail="Exception not found")

    cursor.execute("UPDATE exceptions SET status = 'REJECTED' WHERE id = ?", (exception_id,))
    cursor.execute("INSERT INTO audit_logs (exception_id, action) VALUES (?, 'MANAGER_REJECTED')", (exception_id,))

    conn.commit()
    conn.close()
    return {"message": f"Exception {exception_id} rejected."}

@app.get("/audit-logs")
def get_audit_logs():
    conn = get_connection()
    logs = conn.execute("SELECT * FROM audit_logs ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in logs]
