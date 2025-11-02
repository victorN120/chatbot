import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_sql(user_query):

    prompt = f"""You are a SQL expert. Convert the following question into a SQL query.

Database Schema:
Table: customers
Columns: customer_id (INTEGER), name (TEXT), gender (TEXT), location (TEXT), age (INTEGER)

Rules:
- Only generate SELECT queries
- Return ONLY the SQL query, no explanations
- Gender values are 'Male' or 'Female'

Question: {user_query}

SQL Query:"""


    response = client.chat.completions.create(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.1
    )


    sql_query = response.choices[0].message.content.strip()

    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

    if sql_query.endswith(';'):
        sql_query = sql_query[:-1]

    return sql_query
