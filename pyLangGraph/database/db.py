import os
import sqlite3
from dotenv import load_dotenv
from config.settings import DB_NAME

# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================
load_dotenv()




# ============================================================
# INITIALIZE DATABASE
# ============================================================
def intialize_database():
    connection = sqlite3.connect(DB_NAME)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            fee_paid REAL NOT NULL,
            fee_due REAL NOT NULL,
            batch_time TEXT NOT NULL
        )
        """
    )

    connection.execute(
        """
        INSERT OR IGNORE INTO students
        (student_id, name, course, fee_paid, fee_due, batch_time)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            101,
            "Ravi Kumar",
            "GEN AI and Agentic AI with Python",
            9000,
            9000,
            "7:00 PM IST",
        ),
    )

    connection.commit()
    connection.close()
    print("Database intialized successfully")


# ============================================================
# CALL FUNCTION
# ============================================================

intialize_database()