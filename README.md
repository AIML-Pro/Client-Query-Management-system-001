# Client Query Management System

A simple web application where **clients submit support queries** and a **support team tracks, filters, and closes** them. Built with Python, SQLite, and Streamlit.

---

## What this project does

- **Clients** register, log in, and submit a new query (like a support ticket).
- **Support team** logs in to a dashboard to view all queries, filter them by status/category, see simple charts, and close open queries.
- Every query records when it was **created** and, once resolved, when it was **closed**.

---

## Tools used

| Tool | Why |
|------|-----|
| **Python** | Main programming language |
| **SQLite** | Database that stores users and queries (built into Python, uses the `sqlite3` module, no SQLAlchemy) |
| **Streamlit** | Builds the web pages (login, client form, support dashboard) |
| **Pandas** | Reads the CSV data and shows tables/charts |

> **Note:** The project brief mentions MySQL, but it also allows any SQL database ("SQLite, MySQL, etc."). This project uses **SQLite** because it needs no server, no username, and no password — it is a single file, which makes the project very easy to run anywhere.

---

## Project files

| File | What it does |
|------|--------------|
| `config.py` | The name of the SQLite database file |
| `database.py` | All the functions that talk to the database |
| `setup_database.py` | Run once: creates the tables, loads the data, makes demo logins |
| `app.py` | The main Streamlit web app (login, client page, support dashboard) |
| `synthetic_client_queries.csv` | The dataset (5,200 sample queries) |
| `requirements.txt` | The Python libraries this project needs |

---

## How to run it (step by step)

### Step 1 — Install the Python libraries
Open a terminal in this project folder and run:
```
pip install -r requirements.txt
```

### Step 2 — Set up the database (run once)
```
python setup_database.py
```
This creates the database file, the tables, loads the CSV, and prints two demo logins.

### Step 3 — Start the web app
```
streamlit run app.py
```
Your browser opens automatically. Done!

That's it — no database server to install, no password to set.

---

## Demo logins (created automatically)

| Role | Username | Password |
|------|----------|----------|
| Client | `client1` | `client123` |
| Support | `support1` | `support123` |

You can also create your own accounts on the **Register** tab.

---

## Database tables

**users**
| Column | Type |
|--------|------|
| username | TEXT |
| hashed_password | TEXT (SHA-256, never stored as plain text) |
| role | TEXT (Client / Support) |

**queries**
| Column | Type |
|--------|------|
| query_id | INTEGER (auto number) |
| mail_id | TEXT |
| mobile_number | TEXT |
| query_heading | TEXT (also used as the category) |
| query_description | TEXT |
| status | TEXT (Open / Closed) |
| query_created_time | TEXT (date and time) |
| query_closed_time | TEXT (empty until closed) |

---

## Security note
Passwords are **hashed with SHA-256** using Python's `hashlib` before they are saved. The real password is never stored in the database.
