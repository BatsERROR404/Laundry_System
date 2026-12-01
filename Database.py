import sqlite3
class Database:
    def __init__(self):
        self.connection = sqlite3.connect("laundry.db")
        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                customer_name TEXT NOT NULL,
                customer_id TEXT NOT NULL,
                service TEXT NOT NULL,
                weight REAL NOT NULL,
                price_per_kg REAL NOT NULL,
                total REAL NOT NULL
            )
        """)

        self.connection.commit()

    def add_order(self, order):
        self.cursor.execute("""
            INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            order["order_id"],
            order["customer_name"],
            order["customer_id"],
            order["service"],
            order["weight"],
            order["price_per_kg"],
            order["total"]
        ))

        self.connection.commit()

    def view_orders(self):
        self.cursor.execute("""
            SELECT * FROM orders
        """)

        return self.cursor.fetchall()

    def update_order(self, order_id, name, customer_id,
                     service, weight):

        price_per_kg = 50
        total = weight * price_per_kg

        self.cursor.execute("""
            UPDATE orders
            SET customer_name = ?,
                customer_id = ?,
                service = ?,
                weight = ?,
                total = ?
            WHERE order_id = ?
        """, (x``
        ))

        self.connection.commit()

        return self.cursor.rowcount > 0

    def delete_order(self, order_id):
        self.cursor.execute("""
            DELETE FROM orders
            WHERE order_id = ?
        """, (order_id,))

        self.connection.commit()

        return self.cursor.rowcount > 0

    def close(self):
        self.connection.close()
