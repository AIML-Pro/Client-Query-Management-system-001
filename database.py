# database.py
# -----------------------------------------------------------
# This file has ALL the functions that talk to the SQLite database.
# Every function is small and does ONE simple job.
# We keep all database code here so app.py stays clean and easy to read.
#
# SQLite is built into Python (module: sqlite3), so there is nothing
# extra to install, no server to start, and no password to remember.
# -----------------------------------------------------------

import sqlite3                 # the SQLite database (built into Python)
import hashlib                 # used to hash (scramble) passwords safely
from datetime import datetime  # used to record the current date and time

import config  # our settings (the database file name)


# -----------------------------------------------------------
# 1) CONNECTION HELPER
# -----------------------------------------------------------

def get_connection():
    """Open a connection to our SQLite database file.
    If the file does not exist yet, SQLite creates it automatically."""
    return sqlite3.connect(config.DB_FILE)


# -----------------------------------------------------------
# 2) PASSWORD HASHING
# -----------------------------------------------------------

def hash_password(password):
    """Turn a plain password into a scrambled SHA-256 string.
    We never store the real password, only this scrambled version."""
    return hashlib.sha256(password.encode()).hexdigest()


# -----------------------------------------------------------
# 3) USER FUNCTIONS (register + login)
# -----------------------------------------------------------

def register_user(username, password, role):
    """Create a new user. Returns True if created, False if username exists."""
    conn = get_connection()
    cursor = conn.cursor()

    # First check if the username is already taken
    cursor.execute("SELECT username FROM users WHERE username = ?", (username,))
    if cursor.fetchone() is not None:
        conn.close()
        return False  # username already exists

    # Insert the new user with the hashed password
    hashed = hash_password(password)
    cursor.execute(
        "INSERT INTO users (username, hashed_password, role) VALUES (?, ?, ?)",
        (username, hashed, role),
    )
    conn.commit()  # save the change
    conn.close()
    return True


def check_login(username, password, role):
    """Check if the username + password + role match a real user.
    Returns True if login is correct, otherwise False."""
    conn = get_connection()
    cursor = conn.cursor()

    hashed = hash_password(password)  # hash the typed password the same way
    cursor.execute(
        "SELECT username FROM users WHERE username = ? AND hashed_password = ? AND role = ?",
        (username, hashed, role),
    )
    result = cursor.fetchone()  # None if no match found

    conn.close()
    return result is not None


# -----------------------------------------------------------
# 4) QUERY FUNCTIONS (the support tickets)
# -----------------------------------------------------------

def insert_query(mail_id, mobile_number, query_heading, query_description):
    """Add a new query from a client.
    status starts as 'Open', created time is now, closed time is empty (NULL)."""
    conn = get_connection()
    cursor = conn.cursor()

    created_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # current date + time

    cursor.execute(
        """
        INSERT INTO queries
            (mail_id, mobile_number, query_heading, query_description,
             status, query_created_time, query_closed_time)
        VALUES (?, ?, ?, ?, 'Open', ?, NULL)
        """,
        (mail_id, mobile_number, query_heading, query_description, created_time),
    )
    conn.commit()
    conn.close()


def get_queries(status_filter="All", category_filter="All"):
    """Return a list of queries, optionally filtered by status and category.
    'All' means no filter for that option. Each query comes back as a dictionary."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row  # lets us read columns by name
    cursor = conn.cursor()

    # We build the SQL step by step depending on the chosen filters
    sql = "SELECT * FROM queries WHERE 1 = 1"  # '1=1' is always true, easy to add filters
    values = []

    if status_filter != "All":
        sql += " AND status = ?"
        values.append(status_filter)

    if category_filter != "All":
        sql += " AND query_heading = ?"
        values.append(category_filter)

    sql += " ORDER BY query_id DESC"  # newest first

    cursor.execute(sql, values)
    rows = cursor.fetchall()

    conn.close()
    # Turn the rows into plain dictionaries so app.py can use them easily
    return [dict(row) for row in rows]


def get_categories():
    """Return a sorted list of all query headings (used for the filter menu)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT query_heading FROM queries ORDER BY query_heading")
    rows = cursor.fetchall()  # each row looks like ('Bug Report',)
    conn.close()
    return [row[0] for row in rows]


def close_query(query_id):
    """Mark a query as Closed and record the time it was closed."""
    conn = get_connection()
    cursor = conn.cursor()

    closed_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "UPDATE queries SET status = 'Closed', query_closed_time = ? WHERE query_id = ?",
        (closed_time, query_id),
    )
    conn.commit()
    conn.close()


def get_counts():
    """Return how many queries are total / Open / Closed (for the dashboard numbers)."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM queries")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM queries WHERE status = 'Open'")
    open_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM queries WHERE status = 'Closed'")
    closed_count = cursor.fetchone()[0]

    conn.close()
    return total, open_count, closed_count
