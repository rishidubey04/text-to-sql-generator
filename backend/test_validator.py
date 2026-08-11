from sql_validator import validate_sql


test_queries = [

    "SELECT name, salary FROM employees",

    "SELECT * FROM employees WHERE salary > 70000",

    "DELETE FROM employees",

    "DROP TABLE employees",

    "UPDATE employees SET salary = 0",

    "INSERT INTO employees VALUES (10, 'Test', 'HR', 50000)",

    "ALTER TABLE employees ADD COLUMN test TEXT",

    "CREATE TABLE test (id INTEGER)",

    "SELECT * FROM employees; DELETE FROM employees;"

]


for sql in test_queries:

    print("\n" + "=" * 60)

    print("SQL:")
    print(sql)

    allowed, result = validate_sql(sql)

    if allowed:

        print("RESULT: ALLOWED")
        print(result)

    else:

        print("RESULT: BLOCKED")
        print(result)