import sqlite3
import pandas as pd
from config import DB_NAME

class DatabaseManager:
    def __init__(self, db_name: str = DB_NAME):
        self.db_name = db_name

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def create_database(self):
        """Creates the schema. We still define this manually to ensure correct Primary/Foreign keys."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.executescript("""
            DROP TABLE IF EXISTS Orders;
            DROP TABLE IF EXISTS Products;
            DROP TABLE IF EXISTS Users;
            
            CREATE TABLE Users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT,
                join_date DATE
            );
            
            CREATE TABLE Products (
                id INTEGER PRIMARY KEY,
                name TEXT,
                price REAL,
                category TEXT
            );
            
            CREATE TABLE Orders (
                id INTEGER PRIMARY KEY,
                user_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                order_date DATE,
                FOREIGN KEY(user_id) REFERENCES Users(id),
                FOREIGN KEY(product_id) REFERENCES Products(id)
            );
        """)
        conn.commit()
        conn.close()
        print("Database schema created.")

    def insert_sample_data(self):
        """Creates DataFrames and uses .to_sql() to insert data."""
        conn = self.get_connection()

        # 1. Users Data (20 rows)
        users_data = {
            'id': range(1, 21),
            'name': [
                'Alice Smith', 'Bob Jones', 'Charlie Brown', 'Diana Prince', 'Evan Wright',
                'Fiona Gallagher', 'George Michael', 'Hannah Montana', 'Ian Somerhalder', 'Julia Roberts',
                'Kevin Hart', 'Laura Croft', 'Mike Ross', 'Nancy Wheeler', 'Oscar Isaac',
                'Peter Parker', 'Quentin Tarantino', 'Rachel Green', 'Steve Rogers', 'Tony Stark'
            ],
            'email': [f"user{i}@example.com" for i in range(1, 21)],
            'join_date': [
                '2022-01-15', '2023-05-20', '2023-11-10', '2021-03-30', '2024-01-05',
                '2023-02-14', '2022-08-19', '2021-12-01', '2023-07-22', '2022-04-11',
                '2024-02-28', '2023-09-05', '2022-11-15', '2021-06-20', '2023-12-30',
                '2022-10-08', '2021-05-05', '2023-03-17', '2022-07-04', '2024-01-01'
            ]
        }
        df_users = pd.DataFrame(users_data)
        df_users.to_sql('Users', conn, if_exists='append', index=False)

        # 2. Products Data (20 rows)
        products_data = {
            'id': range(1, 21),
            'name': [
                'Laptop Pro', 'Smartphone X', 'Wireless Headphones', 'Coffee Maker', 'Running Shoes',
                'Gaming Mouse', 'Mechanical Keyboard', 'Monitor 4K', 'USB-C Hub', 'External SSD',
                'Smart Watch', 'Bluetooth Speaker', 'Tablet Air', 'Digital Camera', 'Drone Fly',
                'VR Headset', 'Smart Thermostat', 'Robot Vacuum', 'Electric Toothbrush', 'Hair Dryer'
            ],
            'price': [
                1200.00, 800.00, 150.00, 85.00, 120.00,
                50.00, 100.00, 300.00, 40.00, 110.00,
                250.00, 90.00, 600.00, 500.00, 900.00,
                400.00, 180.00, 220.00, 70.00, 55.00
            ],
            'category': [
                'Electronics', 'Electronics', 'Accessories', 'Home', 'Apparel',
                'Accessories', 'Accessories', 'Electronics', 'Accessories', 'Storage',
                'Wearables', 'Audio', 'Electronics', 'Photography', 'Photography',
                'Gaming', 'Home Automation', 'Home', 'Personal Care', 'Personal Care'
            ]
        }
        df_products = pd.DataFrame(products_data)
        df_products.to_sql('Products', conn, if_exists='append', index=False)

        # 3. Orders Data (20 rows)
        orders_data = {
            'id': range(1, 21),
            'user_id': [1, 2, 1, 3, 4, 5, 2, 6, 7, 8, 1, 9, 10, 2, 11, 12, 13, 14, 15, 3],
            'product_id': [1, 2, 3, 4, 1, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
            'quantity': [1, 2, 1, 1, 1, 3, 1, 2, 1, 5, 2, 1, 1, 1, 2, 1, 1, 3, 1, 2],
            'order_date': [
                '2024-02-01', '2023-06-01', '2024-03-15', '2023-11-12', '2021-04-10',
                '2023-08-22', '2022-09-15', '2023-12-05', '2022-05-20', '2024-01-10',
                '2023-02-28', '2024-03-01', '2022-11-30', '2021-07-25', '2023-10-15',
                '2022-06-12', '2021-08-08', '2023-04-18', '2022-12-12', '2024-02-14'
            ]
        }
        df_orders = pd.DataFrame(orders_data)
        df_orders.to_sql('Orders', conn, if_exists='append', index=False)

        conn.close()
        print(" Data inserted via .to_sql()")

    def execute_sql(self, sql_query: str) -> pd.DataFrame:
        """Executes SQL and returns a Pandas DataFrame."""
        conn = self.get_connection()
        try:
            return pd.read_sql_query(sql_query, conn)
        except Exception as e:
            raise Exception(f"SQL Error: {e}")
        finally:
            conn.close()

    def get_schema_description(self) -> str:
        return """
        Table: Users (id, name, email, join_date)
        Table: Products (id, name, price, category)
        Table: Orders (id, user_id, product_id, quantity, order_date)
        Relationships: Orders.user_id -> Users.id, Orders.product_id -> Products.id
        """