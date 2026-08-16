import csv
import sqlite3


connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

cursor.execute("DELETE FROM users")

cursor.execute("DELETE FROM sqlite_sequence WHERE name='users'")

connection.commit()


with open("users.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        name = row["name"]
        email = row["email"]

        cursor.execute("""
            INSERT INTO users (name, email)
            VALUES (?, ?)
        """, (name, email))
connection.commit()


cursor.execute("SELECT * FROM users")

users = cursor.fetchall()


print("Users stored in database:")

for user in users:
    print(user)

print("Total users:", len(users))
connection.close()