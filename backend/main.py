from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from ai import generate_sql
from query_database import execute_query
from sql_validator import validate_sql


app = FastAPI(
    title="Text-to-SQL Generator",
    description="Natural language interface for querying a SQLite database.",
    version="1.0.0"
)


# =========================
# CORS
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# HEALTH CHECK
# =========================

@app.get("/")
def home():

    return {
        "status": "running",
        "message": "Text-to-SQL API is running"
    }


# =========================
# ASK DATABASE
# =========================

@app.get("/ask")
def ask(question: str):

    if not question.strip():

        return {
            "error": "Please provide a question."
        }

    try:

        print("\n" + "=" * 50)
        print("USER QUESTION:")
        print(question)

        # Generate SQL
        sql = generate_sql(question)

        print("\nGENERATED SQL:")
        print(sql)

        # Validate SQL
        valid, validation_result = validate_sql(sql)

        if not valid:

            print("\nVALIDATION FAILED:")
            print(validation_result)

            return {
                "question": question,
                "generated_sql": sql,
                "error": validation_result
            }

        sql = validation_result

        print("\nVALIDATED SQL:")
        print(sql)

        # Execute SQL
        results = execute_query(sql)

        print("\nRESULTS:")
        print(results)

        return {
            "question": question,
            "generated_sql": sql,
            "results": results
        }

    except Exception as error:

        print("\nERROR:")
        print(str(error))

        return {
            "question": question,
            "error": "Failed to process the question.",
            "details": str(error)
        }