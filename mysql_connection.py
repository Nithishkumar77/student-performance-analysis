import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="student_performance_db"
)

print("MySQL connection successful!")


cursor = connection.cursor()

cursor.execute("SELECT * FROM students")
records = cursor.fetchall()

for row in records:
    print(row)

cursor.close()
connection.close()

print("MySQL connection closed!")