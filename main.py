'''
Develop a simple contact form application with input fields for Name, Email, and Message. The submitted data should be securely stored in a database.
'''
from fastapi import FastAPI, Form
from pydantic import EmailStr
import sqlite3
from sqlite3 import Connection

app = FastAPI()

db: Connection = sqlite3.connect("sqlite.db", check_same_thread=False)
db.execute("""
CREATE TABLE IF NOT EXISTS message (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
""")
db.commit()

@app.post("/submit")
async def submit_message_form(
    name: str = Form(...),
    email: EmailStr = Form(...),
    message: str = Form(...)
):
    """
    Store contact form data securely in sqlite using parameterized queries.
    """
    cur = db.cursor()
    cur.execute(
        "INSERT INTO message (name, email, message) VALUES (?, ?, ?)",
        (name, str(email), message)
    )
    db.commit()
    inserted_id = cur.lastrowid
    return {"id": inserted_id, "name": name, "email": str(email), "message": message}