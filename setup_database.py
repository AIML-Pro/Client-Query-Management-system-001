# setup_database.py
# -----------------------------------------------------------
# RUN THIS FILE ONE TIME before starting the app.
# It will:
#   1) Create the database 'client_query_db'
#   2) Create the 'users' and 'queries' tables
#   3) Load the CSV data into the 'queries' table
#   4) Create 2 ready-to-use demo logins (1 client, 1 support)
#
# How to run it:  python setup_database.py
# -----------------------------------------------------------

import pandas as pd  # used to read the CSV file easily

import config
from database import (
    get_connection,
    get_server_connection,
    hash_password,
)


def create_database():
    """Step 1: create the database if it does not exist yet."""
    conn = get_server_connection()  # connect without a database
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {config.DB_NAME}")
    cursor.close()
    conn.close()
    print("1) Database is ready:", config.DB_NAME)


def create_tables():
    """Step 2: create the two tables we need."""
    conn = get_connection()
    cursor = conn.cursor()

    # users table: stores login info (password is stored hashed, never plain)
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            username TEXT,
            hashed_password TEXT,
            role TEXT
        )
        """
    )

    # queries table: stores every support query / ticket
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS queries (
            query_id INT AUTO_INCREMENT PRIMARY KEY,
            mail_id VARCHAR(255),
            mobile_number VARCHAR(20),
            query_heading VARCHAR(255),
            query_description TEXT,
            status VARCHAR(20),
            query_created_time DATETIME,
            query_closed_time DATETIME
        )
        """
    )

    conn.commit()
    cursor.close()
    conn.close()
    print("2) Tables are ready: users, queries")


def load_csv_data():
    """Step 3: read the CSV and insert all rows into the queries table.
    We only load the data once (if the table is empty)."""
    conn = get_connection()
    cursor = conn.cursor()

    # If there is already data, do not load it again
    cursor.execute("SELECT COUNT(*) FROM queries")
    if cursor.fetchone()[0] > 0:
        print("3) Data already loaded, skipping CSV import.")
        cursor.close()
        conn.close()
        return

    # Read the CSV file
    df = pd.read_csv("synthetic_client_queries.csv")

    # Pandas reads empty cells as 'NaN'. We turn those into None so MySQL
    # stores a real NULL (important for the empty query_closed_time values).
    df = df.where(pd.notnull(df), None)

    # Insert each row one by one using a cursor (cursor-based SQL, as required)
    for _, row in df.iterrows():
        cursor.execute(
            """
            INSERT INTO queries
                (mail_id, mobile_number, query_heading, query_description,
                 status, query_created_time, query_closed_time)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (
                row["mail_id"],
                str(row["mobile_number"]),
                row["query_heading"],
                row["query_description"],
                row["status"],
                row["query_created_time"],
                row["query_closed_time"],
            ),
        )

    conn.commit()
    print("3) Loaded", len(df), "rows from the CSV into the queries table.")
    cursor.close()
    conn.close()


def create_demo_users():
    """Step 4: create one client and one support login so you can test fast."""
    conn = get_connection()
    cursor = conn.cursor()

    demo_users = [
        ("client1", "client123", "Client"),
        ("support1", "support123", "Support"),
    ]

    for username, password, role in demo_users:
        # Only add the user if they do not already exist
        cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
        if cursor.fetchone() is None:
            cursor.execute(
                "INSERT INTO users (username, hashed_password, role) VALUES (%s, %s, %s)",
                (username, hash_password(password), role),
            )

    conn.commit()
    cursor.close()
    conn.close()
    print("4) Demo logins ready:")
    print("      Client  -> username: client1   password: client123")
    print("      Support -> username: support1  password: support123")


# This block runs when you type:  python setup_database.py
if __name__ == "__main__":
    print("Setting up the Client Query Management System database...\n")
    create_database()
    create_tables()
    load_csv_data()
    create_demo_users()
    print("\nAll done! Now run:  streamlit run app.py")
