from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

from database import setup_database, execute_query
from llm import generate_sql


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    setup_database()


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    sql_query: str
    results: list
    count: int

@app.post("/query")
def process_query(request: QueryRequest):
    
    try:
        
        sql_query = generate_sql(request.query)

        
        if not sql_query.upper().startswith("SELECT"):
            raise HTTPException(status_code=400, detail="Only SELECT queries allowed")

        results = execute_query(sql_query)

        return QueryResponse(
            sql_query=sql_query,
            results=results,
            count=len(results)
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if os.path.exists("static"):
    app.mount("/assets", StaticFiles(directory="static/assets"), name="assets")
    app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
