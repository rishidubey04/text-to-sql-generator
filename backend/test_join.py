from query_database import execute_query


sql = """
SELECT
    employees.name,
    employees.department,
    departments.location
FROM employees
JOIN departments
ON employees.department = departments.name;
"""


results = execute_query(sql)


print("JOIN Results:")
print()


for row in results:
    print(row)