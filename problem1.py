import requests
import sqlite3

# API URL
url = "https://openlibrary.org/search.json?q=fiction&limit=30"

# Send request
response = requests.get(url)

if response.status_code == 200:

    data = response.json()

    # Get list of books
    books = data["docs"]

    # Extract required fields
    for book in books:

        title = book.get("title", "Unknown")
        author = book.get("author_name", ["Unknown"])[0]
        publication_year = book.get("first_publish_year", "Unknown")



connection = sqlite3.connect("books.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

cursor.execute("DELETE FROM books")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='books'")
connection.commit()


for book in books:

    title = book.get("title", "Unknown")
    author = book.get("author_name", ["Unknown"])[0]
    publication_year = book.get("first_publish_year", None)

    cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, publication_year))


# Query 1 - get all books
cursor.execute("SELECT * FROM books")

results = cursor.fetchall()

print("All books:")
for row in results:
    print(row)


# Query 2 - count books published from 2000 onwards
cursor.execute("""
SELECT COUNT(id)
FROM books
WHERE publication_year >= 2000
""")

count = cursor.fetchone()

print("Books published from 2000 onwards:", count[0])

connection.close()

