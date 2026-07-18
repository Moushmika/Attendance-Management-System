import sqlite3

connection = sqlite3.connect("attendance.db")

cursor = connection.cursor()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS users(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               username TEXT NOT NULL UNIQUE,
               password TEXT NOT NULL,
               role TEXT NOT NULL)
            """)

cursor.execute("""
               INSERT OR IGNORE INTO USERS(username, password,role)
               VALUES(?,?,?)
               """,("ADMIN","admin123", "Admin"))
connection.commit()
print("Database and Admin user created successfully!!")
connection.close()