import sqlite3
from src.db_connect import get_db_connection
from src.db_connect import DB_Path
"""
    Insert validated users into DB.
    Returns:
        inserted_count
        duplicate_count
        error_count
    """
    
def insert_users(users):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    inserted = 0
    duplicates = 0
    errors = 0
    
    for user in users:
        try:
            cursor.execute(
                """
                insert into users(id,name,email,username) values(?,?,?,?)
                """,
                (
                user.get("id"),
                user.get("name"),
                user.get("email"),
                user.get("username")
                )
                )
            conn.commit()
            inserted +=1
        except sqlite3.IntegrityError:
            # Duplicate id or email
            conn.rollback()
            duplicates+=1
        except Exception:
            conn.rollback()
            errors +=1
    print("INSERT USING DB:", DB_Path)
    conn.close()
    return inserted,errors,duplicates
            
            