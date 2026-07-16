import sqlite3
import sqlite3
from fastapi import FastAPI

app = FastAPI()

# DATABASE CONNECTION : 
# conn connects python to database(phone connection)
# cursor executes SQL queries(peson speaking on phone and giving commands)
# check_same_thread=False is used to handle multithreading issue 

conn = sqlite3.connect("test.db",check_same_thread=False) 
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT
)
""")
conn.commit() ## save data to DB


@app.get("/")
def home():
    return{
        "message":"DB connection was successful"
    }

