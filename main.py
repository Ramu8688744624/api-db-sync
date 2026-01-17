from src.fetch_api import fetch_users
from src.db_connect import create_users_table
from src.validate import validate_users
from src.db_operations import insert_users
from src.report import write_summary, write_error_report
from src.db_connect import get_db_connection
from src.db_connect import DB_Path

def main():
    # Step 1: Fetch users from API
    users = fetch_users()
    total_users = len(users)

    # Step 2: Setup database
    create_users_table()

    # Step 3: Validate users
    valid_users, invalid_users = validate_users(users)

    # Step 4: Insert into DB
    inserted, duplicates, errors = insert_users(valid_users)

    # Step 5: Prepare summary
    summary = {
        "Total Users from API": total_users,
        "Valid Users": len(valid_users),
        "Invalid Users": len(invalid_users),
        "Inserted into DB": inserted,
        "Duplicates Skipped": duplicates,
        "DB Errors": errors
    }

    # Step 6: Write reports
    write_summary(summary)
    write_error_report(invalid_users)

    print("✅ API → DB Sync completed successfully")
    print("📄 Reports generated in output folder")

    conn = get_db_connection()
    cursor = conn.cursor()
    print("SELECT USING DB:", DB_Path)
    

if __name__ == "__main__":
    main()
