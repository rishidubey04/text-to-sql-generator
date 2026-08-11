from query_database import execute_query

results = execute_query(
    "SELECT * FROM employees"
)

for row in results:
    print(row)