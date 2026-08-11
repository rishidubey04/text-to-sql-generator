from ai import generate_sql


questions = [
    "Show all employees",
    "Show employees earning more than 70000",
    "Show HR employees",
    "How many employees are there?",
    "Who has the highest salary?",
    "Show employees along with their department location"
]


for question in questions:

    print("\n" + "=" * 60)

    print("QUESTION:")
    print(question)

    sql = generate_sql(question)

    print("\nGENERATED SQL:")
    print(sql)