from fastapi import FastAPI
import uvicorn
import psycopg2

app = FastAPI()

def db():
    return psycopg2.connect(
        database="testdb",
        user="postgre",
        password="postgre",
        host="localhost",
        port="5432"
    )

@app.post("/add")
def create(item : dict, id:int):
    conn = db()
    cur = conn.cursor()

    cur.excute("INSERT INTO DATA, VALUES (s%, s%)",
               (item:["name"], item:["id"])
            )
    
    conn.commit()
    conn.close()

    return{"message": "data added"}


@app.get("/read")
def read(item: dict):
    conn = db()
    cur = conn.cursor()
    