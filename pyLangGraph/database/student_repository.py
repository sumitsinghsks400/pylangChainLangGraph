import os
import sqlite3
from config.settings import DB_NAME

# READ DATABASE NAME
# ==============================================================================



# ==============================================================================
# Fetch Student Record based on Student ID
# ==============================================================================
def find_student(student_id: int) -> dict | None:
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.cursor()
        row = cur.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,),
        ).fetchone()
        return dict(row) if row is not None else None
    finally:
        conn.close()

