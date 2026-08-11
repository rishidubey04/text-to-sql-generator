import sqlite3

# Connect to the database
connection = sqlite3.connect("../database/company.db")

# Create a cursor
cursor = connection.cursor()

# SQL Query
cursor.execute("SELECT * FROM employees WHERE salary > 70000")

# Store all rows
rows = cursor.fetchall()

# Print rows
for row in rows:
    print(row)

# Close connection
connection.close()