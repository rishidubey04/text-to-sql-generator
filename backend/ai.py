import ollama

from schema import get_schema_text


MODEL_NAME = "qwen3:1.7b"


def clean_sql(response_text: str):
    """
    Cleans SQL returned by the LLM.
    """

    sql = response_text.strip()

    # Remove markdown code blocks
    if sql.startswith("```"):
        lines = sql.splitlines()

        if lines:
            lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        sql = "\n".join(lines).strip()

    # Remove common prefixes
    if sql.lower().startswith("sql:"):
        sql = sql[4:].strip()

    return sql


def generate_sql(question: str):
    """
    Converts a natural-language question into
    SQLite-compatible SQL using Ollama.
    """

    schema = get_schema_text()

    prompt = f"""
You are a SQL generation engine.

Your task is to convert a user's natural-language question
into a valid SQLite SQL query.

DATABASE SCHEMA:
{schema}

USER QUESTION:
{question}

RULES:

1. Return ONLY the SQL query.
2. Do NOT use markdown.
3. Do NOT explain the query.
4. Generate ONLY SELECT queries.
5. Never generate INSERT.
6. Never generate UPDATE.
7. Never generate DELETE.
8. Never generate DROP.
9. Never generate ALTER.
10. Never generate CREATE.
11. Never generate TRUNCATE.
12. Never generate REPLACE.
13. Only use tables and columns that exist in the schema.
14. SQLite-compatible SQL only.
15. Use JOIN when the question requires information from multiple tables.
16. Use appropriate aggregate functions such as COUNT, AVG, SUM, MIN and MAX when required.
17. Use ORDER BY when the user asks for sorting.
18. Use LIMIT when the user asks for a specific number of results.
19. Do not invent tables or columns.

EXAMPLES:

Question:
Show all employees

SQL:
SELECT * FROM employees;

Question:
Show employees earning more than 70000

SQL:
SELECT * FROM employees WHERE salary > 70000;

Question:
Show HR employees

SQL:
SELECT * FROM employees WHERE department = 'HR';

Question:
How many employees are there?

SQL:
SELECT COUNT(*) FROM employees;

Question:
Who has the highest salary?

SQL:
SELECT * FROM employees ORDER BY salary DESC LIMIT 1;

Question:
Show employees along with their department location

SQL:
SELECT e.name, e.department, d.location
FROM employees e
JOIN departments d
ON e.department = d.name;

NOW GENERATE SQL FOR:

{question}
"""

    response = ollama.generate(
        model=MODEL_NAME,
        prompt=prompt,
        options={
            "temperature": 0
        }
    )

    sql = clean_sql(response["response"])

    return sql