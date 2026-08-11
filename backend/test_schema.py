from schema import get_schema


schema = get_schema()


print("\nDATABASE SCHEMA:")
print("=" * 50)


for table in schema:

    print(f"\nTable: {table['table']}")

    print("Columns:")

    for column in table["columns"]:

        print(
            f"- {column['name']} ({column['type']})"
        )