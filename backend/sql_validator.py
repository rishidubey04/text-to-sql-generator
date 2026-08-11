import re


FORBIDDEN_KEYWORDS = [
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "CREATE",
    "TRUNCATE",
    "REPLACE",
    "ATTACH",
    "DETACH",
]


def validate_sql(sql: str):
    """
    Validates generated SQL.

    Only SELECT queries are allowed.
    """

    if not sql:
        return False, "No SQL query was generated."

    # Remove whitespace
    cleaned_sql = sql.strip()

    # Remove markdown code fences if the model accidentally returns them
    cleaned_sql = re.sub(
        r"```sql\s*",
        "",
        cleaned_sql,
        flags=re.IGNORECASE
    )

    cleaned_sql = re.sub(
        r"```\s*",
        "",
        cleaned_sql,
        flags=re.IGNORECASE
    )

    cleaned_sql = cleaned_sql.strip()

    # Query must start with SELECT
    if not re.match(
        r"^\s*SELECT\b",
        cleaned_sql,
        re.IGNORECASE
    ):
        return False, "Only SELECT queries are allowed."

    # Block dangerous SQL keywords
    for keyword in FORBIDDEN_KEYWORDS:

        if re.search(
            rf"\b{keyword}\b",
            cleaned_sql,
            re.IGNORECASE
        ):
            return False, f"{keyword} queries are not allowed."

    # Block multiple statements
    statements = [
        statement.strip()
        for statement in cleaned_sql.split(";")
        if statement.strip()
    ]

    if len(statements) > 1:
        return False, "Multiple SQL statements are not allowed."

    return True, cleaned_sql