import sqlite3

class ProductModel:
    def __init__(self):
        self.conn = sqlite3.connect("pos.db")
        self.create_table()
        self.conn.close()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL
            )
        """)
        self.conn.commit()

    def add_product(self, name, price, stock):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", (name, price, stock))
        conn.commit()
        conn.close()

    def update_product(self, product_id, name, price, stock):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE products SET name=?, price=?, stock=? WHERE id=?", (name, price, stock, product_id))
        conn.commit()
        conn.close()

    def delete_product(self, product_id):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id=?", (product_id,))
        conn.commit()
        conn.close()

    def get_all_products(self):
        conn = sqlite3.connect("pos.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()
        conn.close()
        return products
