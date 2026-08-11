import sqlite3

from database import DATABASE_NAME


connection = sqlite3.connect(DATABASE_NAME)

cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    location TEXT NOT NULL
)
""")


departments = [
    (1, "Engineering", "Bangalore"),
    (2, "Finance", "Mumbai"),
    (3, "HR", "Delhi"),
    (4, "Marketing", "Pune")
]


cursor.executemany("""
INSERT OR IGNORE INTO departments (id, name, location)
VALUES (?, ?, ?)
""", departments)


connection.commit()

connection.close()


print("Departments table created successfully.")