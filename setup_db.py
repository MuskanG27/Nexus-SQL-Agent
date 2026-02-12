import sqlite3

def init_db():
    conn = sqlite3.connect("company_data.db")
    cursor = conn.cursor()

    # Table 1: Sales transactions
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY,
        product TEXT,
        amount REAL,
        region TEXT,
        date TEXT
    )
    """)

    # Table 2: Product metadata for JOINS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS product_info (
        product_name TEXT PRIMARY KEY,
        category TEXT,
        unit_cost REAL
    )
    """)

    # Expanded mock data
    sales_data = [
        (1, 'Laptop', 1200.00, 'North', '2026-01-01'),
        (2, 'Mouse', 25.50, 'South', '2026-01-02'),
        (3, 'Monitor', 300.00, 'North', '2026-01-03'),
        (4, 'Keyboard', 75.00, 'East', '2026-01-04'),
        (5, 'Laptop', 1200.00, 'West', '2026-01-05'),
        (6, 'Mouse', 30.00, 'North', '2026-01-06')
    ]

    product_metadata = [
        ('Laptop', 'Electronics', 800.00),
        ('Mouse', 'Accessories', 5.00),
        ('Monitor', 'Electronics', 150.00),
        ('Keyboard', 'Accessories', 20.00),
        ('Webcam', 'Accessories', 45.00)
    ]

    cursor.executemany("INSERT OR IGNORE INTO sales VALUES (?, ?, ?, ?, ?)", sales_data)
    cursor.executemany("INSERT OR IGNORE INTO product_info VALUES (?, ?, ?)", product_metadata)

    conn.commit()
    conn.close()
    print("--- DATABASE 'company_data.db' UPDATED FOR COMPLEX QUERIES ---")

if __name__ == "__main__":
    init_db()