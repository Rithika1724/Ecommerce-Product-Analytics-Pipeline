import pyodbc

class DatabaseHandler:

    def __init__(self):

        self.conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost\\SQLEXPRESS;"
            "DATABASE=ProductDB;"
            "Trusted_Connection=yes;"
        )

        self.cursor = self.conn.cursor()

    def create_table(self):

        self.cursor.execute("""
        IF OBJECT_ID('Products','U') IS NULL
        CREATE TABLE Products(
            ProductID VARCHAR(20),
            ProductName VARCHAR(255),
            Category VARCHAR(100),
            Price FLOAT,
            Rating INT,
            Discount INT
        )
        """)

        self.conn.commit()

    def insert_products(self, df):

        for _, row in df.head(10).iterrows():

            self.cursor.execute("""
            INSERT INTO Products
            VALUES (?, ?, ?, ?, ?, ?)
            """,

            row["ProductID"],
            row["ProductName"],
            row["Category"],
            row["Price"],
            row["Rating"],
            row["Discount"]
            )

        self.conn.commit()

    def close(self):
        self.cursor.close()
        self.conn.close()