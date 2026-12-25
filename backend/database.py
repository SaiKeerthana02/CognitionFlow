import sqlite3

DB_NAME = "cognitionflow.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            product_name TEXT,
            payment_status TEXT,
            order_status TEXT
        )
    """)

    # Inventory table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            product_name TEXT PRIMARY KEY,
            stock_count INTEGER
        )
    """)

    # Exceptions table (Human-in-the-Loop)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exceptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            exception_type TEXT,
            ai_recommendation TEXT,
            status TEXT DEFAULT 'PENDING'
        )
    """)

    # Audit Logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exception_id INTEGER,
            action TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Sample data (only if empty)
    cursor.execute("SELECT COUNT(*) FROM inventory")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO inventory VALUES ('Laptop Pro', 0)")
        cursor.execute("INSERT INTO inventory VALUES ('Wireless Mouse', 15)")
        cursor.execute("""
            INSERT INTO orders (customer_name, product_name, payment_status, order_status)
            VALUES ('Sai Kumar', 'Laptop Pro', 'PAID', 'PROCESSING')
        """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
