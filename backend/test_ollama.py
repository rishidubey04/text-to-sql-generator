from ollama_ai import ask_ollama


prompt = """
You are a SQL generator.

Database schema:

Table: employees
Columns:
- id INTEGER
- name TEXT
- department TEXT
- salary INTEGER

Rules:
1. Generate ONLY SQL.
2. Only generate SELECT queries.
3. Do not generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, or other commands.
4. Use SQLite-compatible SQL.
5. Do not use markdown.
6. Do not explain the SQL.

User question:

Show employees earning more than 70000
"""


result = ask_ollama(prompt)

print("Generated SQL:")
print(result)