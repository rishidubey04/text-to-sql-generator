import sqlite3

from database import DATABASE_NAME


def get_schema():
    """
    Reads the SQLite database and returns information
    about all user-created tables and their columns.
    """

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%';
    """)

    tables = cursor.fetchall()

    schema = []

    for table in tables:

        table_name = table[0]

        cursor.execute(
            f"PRAGMA table_info('{table_name}')"
        )

        columns = cursor.fetchall()

        schema.append({
            "table": table_name,
            "columns": [
                {
                    "name": column[1],
                    "type": column[2]
                }
                for column in columns
            ]
        })

    connection.close()

    return schema


def get_schema_text():
    """
    Converts the database schema into a text format
    that can be passed to the LLM.
    """

    schema = get_schema()

    lines = []

    for table in schema:

        lines.append(f"Table: {table['table']}")

        for column in table["columns"]:
            lines.append(
                f"- {column['name']} ({column['type']})"
            )

        lines.append("")

    return "\n".join(lines)