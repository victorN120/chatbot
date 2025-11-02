# Customer Chatbot - Simple Version

A simple chatbot that lets us query customer data using LLms.

## Setup

1. Install dependencies:

pip install -r requirements.txt


2. Run the application:

python main.py


3. Open browser: http://127.0.0.1:8000


## How it works

1. User enters question in natural language
2. Question sent to Groq LLM (Llama 3.3)
3. LLM generates SQL query
4. SQL executed on SQLite database
5. Results displayed in table

## Example Queries

- "Show me all female customers from Mumbai"
- "List all customers"
- "How many customers are in Delhi?"
- "Show me all male customers"
