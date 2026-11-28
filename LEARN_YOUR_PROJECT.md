# Understand Your Project (Plain English Study Guide)

Read this 2-3 times. By the end you will understand your whole project and be able to explain it in your own words. No coding knowledge needed to READ this — it explains everything simply.

---

## 1. The big picture (say this in one breath)

> "It's a support ticket system. Clients submit problems. Support staff see them, and close them when solved."

That's the whole project. Everything else is just details of HOW.

---

## 2. The story of how it works (follow the arrows)

```
A person opens the app
        |
        v
   LOGIN SCREEN  --> they type username + password + pick a role (Client or Support)
        |
        v
   Is the role Client or Support?
        |
   ----------------------
   |                    |
   v                    v
CLIENT PAGE         SUPPORT DASHBOARD
Submit a query      See all queries, charts, filters
(saved as "Open")   Close a query (becomes "Closed")
```

That is the entire flow. If you can draw or say this, you understand the project.

---

## 3. What each file does (one simple sentence each)

Think of it like a restaurant team — each file has one job:

| File | Plain English job |
|------|-------------------|
| `config.py` | Holds the database file name. One tiny setting. |
| `database.py` | The "waiter" — carries messages between the app and the database (login, save query, close query). |
| `setup_database.py` | The "setup crew" — run ONCE to build the tables and load the 5,200 queries. |
| `app.py` | The "dining area" — the actual screens the user sees and clicks. |
| `synthetic_client_queries.csv` | The data — 5,200 sample queries. |

**If asked "how is your project organized?":**
> "I split it into separate files, each with one job. `database.py` handles all data,
> `app.py` is the website, and `setup_database.py` loads the data once. This keeps it clean and reusable."

---

## 4. The 5 things you MUST understand (the core ideas)

### Idea 1 — Two types of users
There are **Clients** (who have problems) and **Support** (who solve them). The role decides which screen you see after login.

### Idea 2 — A query has a life cycle
A query is born **"Open"** (not solved). When support fixes it, it becomes **"Closed"**.
- When created → the time is saved (`query_created_time`).
- When closed → the closed time is saved (`query_closed_time`).

### Idea 3 — Passwords are hashed
We never save the real password. We scramble it with **SHA-256** (a one-way lock). So the database only stores the scrambled version. This is for **security**.

### Idea 4 — The data is stored in a database (SQLite)
All queries and users live in a database file. We use SQL commands to talk to it:
- `INSERT` = add a new query
- `SELECT` = read/show queries
- `UPDATE` = close a query (change status to Closed)

### Idea 5 — The website is made with Streamlit
Streamlit turns Python into a web page. Commands like `st.button()` make a button, `st.text_input()` makes a box. **Only Python, no HTML.**

---

## 5. Data Transformation — what you did to the data (earns marks!)

The raw file was an Excel file with slightly wrong column names. You cleaned it:
1. **Renamed columns** to match the project (e.g. `client_email` → `mail_id`, `date_raised` → `query_created_time`).
2. **Fixed the status value** `"Opened"` → `"Open"` so it's consistent.
3. **Handled empty cells** — open queries have no closed-time, so those stay empty (NULL).
4. **Saved as CSV** so the database can load it easily.

**Say this:** *"I cleaned the raw data — renamed the columns to match my design, fixed the status wording, handled the empty closed-times, and saved it as a CSV to load into the database."*

---

## 6. Insights from the data (say these — they earn marks)

- There are **5,200 queries** total: **54 Open** and **5,146 Closed**.
- The **most common query types** are UI Feedback, Feature Request, and Bug Report.
- **Support efficiency** = how long queries take = closed time − created time.
- Most queries get closed within a few days, which shows good support performance.

---

## 7. How to REALLY learn it (do this before the evaluation)

1. **Run the app** (`streamlit run app.py`) and click every button. Watch what happens.
2. **Open `app.py`** and read the comments (the green text). Each one explains the line.
3. **Open `database.py`** and read the function names: `register_user`, `check_login`,
   `insert_query`, `close_query`. The names tell you what they do.
4. **Practice saying Section 1, 2, and 4 out loud** in your own words.
5. **Do the demo loop 3 times** until it feels natural.

You don't need to memorize code. You need to understand the STORY (Section 2) and the 5 IDEAS (Section 4). That's enough to present confidently and answer the mock questions.

---

## 8. If they ask something you don't know

Say this calmly:
> "I'm not 100% sure about that exact detail, but what I do know is..." — then explain the part you understand.

Honesty + explaining what you DO know is always better than guessing or going silent.
