import sqlite3

class DatabaseHandler:
    def __init__(self,db_name="products.db"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def initialize_db(self,script_path="database.sql"):
        with open(script_path,"r") as sql_file:
            sql_script = sql_file.read()
        self.cursor.executescript(sql_script)
        self.connection.commit()

    def add_product(self,id,name,price,quantity):
        self.cursor.execute(
            "INSERT INTO products (id,name,price,quantity) VALUES (?,?,?,?)",
            (id,name,price,quantity),
        )
        self.connection.commit()

    def get_products(self):
        self.cursor.execute("SELECT * FROM products")
        return self.cursor.fetchall()

    def update_product(self,product_id,name,price,quantity):
        self.cursor.execute(
            "UPDATE products SET name = ?,price = ?,quantity = ? WHERE id = ?",
            (name,price,quantity,product_id),
        )
        self.connection.commit()

    def delete_product(self,product_id):
        
        query = "DELETE FROM products WHERE id = " + str(product_id)



        self.cursor.execute(query)
        self.connection.commit()

    def close(self):
        self.connection.close()
