import mysql.connector

db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="Kavya@123",
    database="ecommerce_db"
)

print("Database Connected Successfully!")