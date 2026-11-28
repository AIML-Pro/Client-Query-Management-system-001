# database.py
# -----------------------------------------------------------
# This file has ALL the functions that talk to the MySQL database.
# Every function is small and does ONE simple job.
# We keep all database code here so app.py stays clean and easy to read.
# -----------------------------------------------------------

import hashlib                 # used to hash (scramble) passwords safely
import mysql.connector         # the MySQL connector (no SQLAlchemy, as required)
from datetime import datetime  # used to record the current date and time

import config  # our settings (host, user, password, database name)


# -----------------------------------------------------------
# 1) CONNECTION HELPERS
# -----------------------------------------------------------

def get_connection():
    """Open a connection to our project database (client_query_db)."""
    return mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
    )


def get_server_connection():
    """Open a connection to MySQL WITHOUT a database.
    We use this only once, to CREATE the database the first time."""
    return mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
    )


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
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    if cursor.fetchone() is not None:
        cursor.close()
        conn.close()
        return False  # username already exists

    # Insert the new user with the hashed password
    hashed = hash_password(password)
    cursor.execute(
        "INSERT INTO users (username, hashed_password, role) VALUES (%s, %s, %s)",
        (username, hashed, role),
    )
    conn.commit()  # save the change
    cursor.close()
    conn.close()
    return True


def check_login(username, password, role):
    """Check if the username + password + role match a real user.
    Returns True if login is correct, otherwise False."""
    conn = get_connection()
    cursor = conn.cursor()

    hashed = hash_password(password)  # hash the typed password the same way
    cursor.execute(
        "SELECT username FROM users WHERE username = %s AND hashed_password = %s AND role = %s",
        (username, hashed, role),
    )
    result = cursor.fetchone()  # None if no match found

    cursor.close()
    conn.close()
    return result is not None


# -----------------------------------------------------------
# 4) QUERY FUNCTIONS (the support tickets)
# -----------------------------------------------------------

def insert_query(mail_id, mobile_number, query_heading, query_description):
    """Add a new query from a client.
    status starts as 'Open', created time is now, closed time is empty."""
    conn = get_connection()
    cursor = conn.cursor()

    created_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # current date + time

    cursor.execute(
        """
        INSERT INTO queries
            (mail_id, mobile_number, query_heading, query_description,
             status, query_created_time, query_closed_time)
        VALUES (%s, %s, %s, %s, 'Open', %s, NULL)
        """,
        (mail_id, mobile_number, query_heading, query_description, created_time),
    )
    conn.commit()
    cursor.close()
    conn.close()


def get_queries(status_filter="All", category_filter="All"):
    """Return a list of queries, optionally filtered by status and category.
    'All' means no filter for that option."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)  # dictionary=True gives nice column names

    # We build the SQL step by step depending on the chosen filters
    sql = "SELECT * FROM queries WHERE 1 = 1"  # '1=1' is always true, easy to add filters
    values = []

    if status_filter != "All":
        sql += " AND status = %s"
        values.append(status_filter)

    if category_filter != "All":
        sql += " AND query_heading = %s"
        values.append(category_filter)

    sql += " ORDER BY query_id DESC"  # newest first

    cursor.execute(sql, values)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return rows


def get_categories():
    """Return a sorted list of all query headings (used for the filter menu)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT query_heading FROM queries ORDER BY query_heading")
    rows = cursor.fetchall()  # each row looks like ('Bug Report',)
    cursor.close()
    conn.close()
    return [row[0] for row in rows]


def close_query(query_id):
    """Mark a query as Closed and record the time it was closed."""
    conn = get_connection()
    cursor = conn.cursor()

    closed_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "UPDATE queries SET status = 'Closed', query_closed_time = %s WHERE query_id = %s",
        (closed_time, query_id),
    )
    conn.commit()
    cursor.close()
    conn.close()


def get_counts():
    """Return how many queries are Open and Closed (used for the dashboard numbers)."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM queries")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM queries WHERE status = 'Open'")
    open_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM queries WHERE status = 'Closed'")
    closed_count = cursor.fetchone()[0]

    cursor.close()
    conn.close()
    return total, open_count, closed_count
