import sqlite3
from datetime import datetime

class SaleModel:
    def __init__(self):
        self.conn = sqlite3.connect("pos.db")
        self.create_tables()
        self.conn.close()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                total_amount REAL,
                date TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sale_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                price REAL
            )
        """)
        self.conn.commit()

    def create_sale(self, total_amount, cart_items):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("INSERT INTO sales (total_amount, date) VALUES (?, ?)", (total_amount, date_str))
        sale_id = cursor.lastrowid
        for item in cart_items:
            cursor.execute("INSERT INTO sales_items (sale_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
                           (sale_id, item['id'], item['quantity'], item['price']))
        conn.commit()
        conn.close()
        return sale_id

    def get_sales_report(self, start_date=None, end_date=None):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        query = "SELECT id, date, total_amount FROM sales WHERE 1=1"
        params = []
        if start_date:
            query += " AND date(date) >= date(?)"
            params.append(start_date)
        if end_date:
            query += " AND date(date) <= date(?)"
            params.append(end_date)
        cursor.execute(query, params)
        sales = cursor.fetchall()
        conn.close()
        return sales
