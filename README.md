🚀API to Database Sync Automation (Python + SQLite)
📌 Project Overview

This project automates the process of fetching data from a REST API, validating it, and syncing it into a database with proper error handling, duplicate detection, and reporting.

It represents a real-world backend / automation engineering scenario, where external API data must be validated and reliably stored in a database.

🎯 Why This Project Matters

This project demonstrates job-oriented backend automation skills, including:

REST API integration

Data validation using business rules and regex

Database schema design and constraints

Transaction handling (commit & rollback)

Duplicate detection

Error reporting

Modular, production-style Python code

Debugging real-world issues (schema mismatch, silent DB failures)

This is not tutorial-level code, but an industry-style automation project.

🛠 Tech Stack Used

Python 3

REST APIs

requests – API calls

SQLite3 – Database

Regular Expressions (regex) – Data validation

CSV – Reporting

Modular Python architecture

📂 Project Structure
api-db-sync/
│
├── src/
│   ├── fetch_api.py          # Fetch users from API
│   ├── db_connect.py         # DB connection & table creation
│   ├── validate.py           # Data validation logic
│   ├── db_operations.py      # DB insert & duplicate handling
│   └── report.py             # Summary & error reports
│
├── database/
│   └── users.db              # SQLite database
│
├── output/
│   ├── summary.csv           # Execution summary report
│   └── errors.csv            # Invalid data report
│
├── main.py                   # Project entry point
├── requirements.txt
└── README.md

🔄 Workflow Explanation
1️⃣ Fetch API Data

User data is fetched from a REST API using requests.

2️⃣ Validate Data

Mandatory fields are checked (id, name, username, email)

Email format validated using regex

Invalid records captured with error reasons

3️⃣ Database Setup

SQLite database is created

Table schema includes:

PRIMARY KEY on id

UNIQUE constraint on email

4️⃣ Insert into Database

Valid records are inserted

Duplicate records are skipped safely

Transactions handled using commit() and rollback()

5️⃣ Reporting

Summary report generated (counts & metrics)

Error report generated for invalid records

📊 Sample Summary Output
Metric,Value
Total Users from API,10
Valid Users,10
Invalid Users,0
Inserted into DB,10
Duplicates Skipped,0
DB Errors,0

⚠️ Error Handling & Reliability

API failure handling

SQLite IntegrityError handling

Transaction rollback on failures

Absolute DB paths to avoid multiple DB file issues

Schema mismatch issues debugged and resolved

▶️ How to Run the Project
1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Run the Automation
python main.py

🧪 What This Project Proves

✅ Strong Python automation skills
✅ REST API handling
✅ Database fundamentals (constraints, transactions)
✅ Data validation using regex
✅ Real-world debugging experience
✅ Clean, modular backend code
✅ Resume-ready automation project

🚀 Future Enhancements

MySQL / PostgreSQL support

Logging using Python logging module

Retry mechanism for API failures

Environment-based configuration

Dockerization

👨‍💻 Author

Ramu Avudurthi
Python Automation | Backend | API Automation