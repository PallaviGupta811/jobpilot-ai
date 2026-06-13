import sqlite3


def create_table():

    conn = sqlite3.connect("jobpilot.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        role TEXT,
        status TEXT,
        ats_score INTEGER
    )
    """)

    conn.commit()
    conn.close()

def add_application(
    company,
    role,
    status,
    ats_score
):

    conn = sqlite3.connect("jobpilot.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO applications
        (
            company,
            role,
            status,
            ats_score
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            company,
            role,
            status,
            ats_score
        )
    )

    conn.commit()
    conn.close()

import pandas as pd


def get_applications():

    conn = sqlite3.connect(
        "jobpilot.db"
    )

    df = pd.read_sql_query(
        "SELECT * FROM applications",
        conn
    )

    conn.close()

    return df
def get_status_counts():

    conn = sqlite3.connect("jobpilot.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT status, COUNT(*)
    FROM applications
    GROUP BY status
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def get_status_counts():

    conn = sqlite3.connect("jobpilot.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT status, COUNT(*)
    FROM applications
    GROUP BY status
    """)

    data = cursor.fetchall()

    conn.close()

    return data