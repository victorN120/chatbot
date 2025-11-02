import sqlite3

def setup_database():
    conn = sqlite3.connect('customers.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            gender TEXT NOT NULL,
            location TEXT NOT NULL,
            age INTEGER
        )
    ''')
    cursor.execute("SELECT COUNT(*) FROM customers")
    if cursor.fetchone()[0] == 0:

        sample_customers = [
            ("Priya Sharma", "Female", "Mumbai", 28),
            ("vijay Verma", "Male", "Mumbai", 35),
            ("Anjali Patel", "Female", "Hyderabad", 42),
            ("Virat kohli", "Male", "Bangalore", 31),
            ("Sneha Reddy", "Female", "Hyderabad", 26),
            ("Arjun Kumar", "Male", "Bangalore", 39),
            ("Kavita Desai", "Female", "Pune", 33),
            ("Anuj Gupta", "Male", "Delhi", 45),
        ]

        cursor.executemany(
            "INSERT INTO customers (name, gender, location, age) VALUES (?, ?, ?, ?)",
            sample_customers
        )
        conn.commit()
        print("Database created and seeded with sample data")
    else:
        print("Database already exists")

    conn.close()

def execute_query(sql_query):
    conn = sqlite3.connect('customers.db')
    conn.row_factory = sqlite3.Row  
    cursor = conn.cursor()

    cursor.execute(sql_query)
    results = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return results
