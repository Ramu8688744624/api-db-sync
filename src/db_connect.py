import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_Path = os.path.join(BASE_DIR,"database","users.db")

#Create and return SQLite DB connection 
def get_db_connection():
    return sqlite3.connect(DB_Path)

#Create users table if it does not exist
def create_users_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    username TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()
    
