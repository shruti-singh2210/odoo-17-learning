
from fastapi import FastAPI
from psycopg2 import connect
import uvicorn

app = FastAPI()
 
def db():
    return connect(
        database="postgres",
        user="postgres",
        password="postgre",
        host="localhost",
        port="5432"
    )


@app.post("/add")
def create(item: dict):
    conn = db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO DATA (name,email,password,phone) VALUES (%s, %s, %s, %s)",
        (item["name"], item["email"], item["password"], item["phone"])
    )

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "data added"}


@app.get("/get")
def get():
    conn = db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM data")
    result = cur.fetchall()

    cur.close()
    conn.close()

    return result



@app.patch("/update")
def update(item: dict, id: int):
    conn = db()
    cur = conn.cursor()

    cur.execute(
        "UPDATE data SET name=%s, email=%s, password=%s, phone=%s WHERE id=%s",
        (item["name"], item["email"], item["password"], item["phone"], id)
    )

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "data updated"}


@app.delete("/delete/{id}")
def delete(id: int):
    conn = db()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM data WHERE id=%s",
        (id,)
    )

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "data deleted"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
