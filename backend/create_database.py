import sqlite3

# Connect to the database (creates it if it doesn't exist)
connection = sqlite3.connect("../database/company.db")

# Create a cursor to execute SQL commands
cursor = connection.cursor()

# Create the employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
)
""")

# Insert sample data
employees = [
    ("Rishi", "Engineering", 80000),
    ("Rahul", "Marketing", 60000),
    ("Aman", "Finance", 70000),
    ("Priya", "Engineering", 90000),
    ("Neha", "HR", 55000)
]

cursor.executemany(
    """
    INSERT INTO employees(name, department, salary)
    VALUES (?, ?, ?)
    """,
    employees
)

# Save changes
connection.commit()

# Close the database
connection.close()

print("Database created successfully!")