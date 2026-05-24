import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="testdb"
)

print("Connected successfully 🚀")
conn.close()



