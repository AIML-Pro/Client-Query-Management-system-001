# Client Query Management System

A simple web application where **clients submit support queries** and a **support team tracks, filters, and closes** them. Built with Python, MySQL, and Streamlit.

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
| **MySQL** | Database that stores users and queries (`mysql-connector-python`, no SQLAlchemy) |
| **Streamlit** | Builds the web pages (login, client form, support dashboard) |
| **Pandas** | Reads the CSV data and shows tables/charts |

---

## Project files

| File | What it does |
|------|--------------|
| `config.py` | One place for your MySQL settings (host, user, password) |
| `database.py` | All the functions that talk to the database |
| `setup_database.py` | Run once: creates the database, tables, loads data, makes demo logins |
| `app.py` | The main Streamlit web app (login, client page, support dashboard) |
| `synthetic_client_queries.csv` | The dataset (5,200 sample queries) |
| `requirements.txt` | The Python libraries this project needs |

---

## How to run it (step by step)

### Step 1 — Install MySQL
Install **MySQL Community Server** and remember the password you set for the `root` user.
(Download: https://dev.mysql.com/downloads/)

### Step 2 — Install the Python libraries
Open a terminal in this project folder and run:
```
pip install -r requirements.txt
```

### Step 3 — Add your MySQL password
Open `config.py` and change this line to your own MySQL password:
```python
DB_PASSWORD = "root"
```

### Step 4 — Set up the database (run once)
```
python setup_database.py
```
This creates the database, the tables, loads the CSV, and prints two demo logins.

### Step 5 — Start the web app
```
streamlit run app.py
```
Your browser opens automatically. Done!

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
| query_id | INT (auto number) |
| mail_id | VARCHAR |
| mobile_number | VARCHAR |
| query_heading | VARCHAR (also used as the category) |
| query_description | TEXT |
| status | VARCHAR (Open / Closed) |
| query_created_time | DATETIME |
| query_closed_time | DATETIME (empty until closed) |

---

## Security note
Passwords are **hashed with SHA-256** using Python's `hashlib` before they are saved. The real password is never stored in the database.
