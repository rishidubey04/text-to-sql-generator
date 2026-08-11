from query_database import execute_query


queries = [

    "SELECT * FROM employees",

    "SELECT * FROM employees WHERE salary > 70000",

    "SELECT COUNT(*) FROM employees",

    """
    SELECT e.name, e.department, d.location
    FROM employees e
    JOIN departments d
    ON e.department = d.name
    """

]


for sql in queries:

    print("\n" + "=" * 60)

    print("SQL:")
    print(sql)

    result = execute_query(sql)

    print("\nCOLUMNS:")
    print(result["columns"])

    print("\nROWS:")

    for row in result["rows"]:
        print(row)