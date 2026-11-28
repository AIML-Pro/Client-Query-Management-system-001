# Evaluation Day Plan (30 Minutes, 60 Marks)

This file maps your live evaluation **minute by minute** and **mark by mark**, so you know exactly what to say and do. Keep `HOW_TO_PRESENT.md` open too — that one has the deeper scripts.

---

## PART A — The 30-minute schedule (what to do in each block)

| # | Section | Time | What you do |
|---|---------|------|-------------|
| 1 | Self Introduction | 3 min | Introduce yourself |
| 2 | Problem Statement + Project Explanation | 12 min | Explain + live demo |
| 3 | Mock: 1-2 questions per technology | 10 min | Answer their questions |
| 4 | Feedback | 5 min | Listen and thank them |

---

### 1) Self Introduction — 3 minutes

A simple structure (adjust with your real details):

> "Hello, my name is **[your name]**. I recently completed the **Data Science course**.
> I enjoy working with **Python and data**. In this course I learned Python, Pandas, SQL,
> and Streamlit. Today I will present my project — a **Client Query Management System**.
> I'm happy to walk you through it."

**Tip:** Keep it short, smile, speak slowly. Don't rush.

---

### 2) Problem Statement + Project Explanation — 12 minutes (MOST IMPORTANT)

Do it in this order:

**(a) The problem (1 min)**
> "Companies receive many customer support queries. Without a system, they get lost.
> My project lets clients submit queries and lets the support team track and close them,
> and it measures how fast queries are resolved."

**(b) The solution overview (1 min)**
> "It has two types of users — Clients and Support — and three screens: a login screen,
> a client page to submit queries, and a support dashboard to manage them."

**(c) LIVE DEMO (7 min) — do this on screen, step by step:**
1. Run `streamlit run app.py`.
2. **Login as Support** (`support1` / `support123`) → show the Total / Open / Closed numbers, the two charts, and the filters.
3. **Log out, login as Client** (`client1` / `client123`) → fill the form and submit a new query. Say: *"Notice it is saved as Open with the created time automatically."*
4. **Log back in as Support** → show the new query appears → **Close it** → say: *"Now the status is Closed and the closed time is saved automatically."*
5. Point out the Open count went down and Closed went up.

**(d) How the code is organized (2 min)**
> "I kept my code modular — in separate files so it's clean and reusable:
> - `config.py` → database setting in one place
> - `database.py` → all database functions (login, insert, close)
> - `setup_database.py` → creates tables and loads the data, run once
> - `app.py` → the Streamlit website
> This separation means if I change the database, I only edit one file."

**(e) Security point (1 min)**
> "Passwords are never stored directly. I hash them with SHA-256 using `hashlib`, so even if
> someone opened the database, they could not read the real password."

---

### 3) Mock Questions — 10 minutes (1-2 per technology)

They will ask about each technology you used. **Prepared answers below** (Part C). Stay calm — if you don't know something, say *"I'm not fully sure, but I think..."* and explain what you do know.

---

### 4) Feedback — 5 minutes

Just listen, take notes, and say:
> "Thank you for the feedback, I will work on these points."

Don't argue. Write down anything they suggest.

---

## PART B — How to score full marks on all 6 metrics (60 total)

| # | Metric | Marks | How YOU earn it |
|---|--------|-------|-----------------|
| 1 | **Code Quality / Data Transformations** | 10 | Code is clean and commented; show how you **cleaned the Excel → CSV** (renamed columns to match the brief, changed "Opened" → "Open", handled empty closed-times as NULL). Mention this out loud. |
| 2 | **Proper Documentation (README / insights)** | 10 | Open your **README.md** and show it. Mention the insights: most common query types, Open vs Closed counts, resolution time = closed − created. |
| 3 | **Code Reusability (Modular Programming)** | 10 | Point to your **separate files** and **reusable functions** (`get_connection`, `insert_query`, `close_query`). Say: "Each function does one job and I reuse them everywhere." |
| 4 | **Presentation** | 10 | Speak clearly, follow this plan, do a smooth live demo. Practice once before. |
| 5 | **Task Accomplishment** | 10 | The app fully works: login, submit, filter, close, charts. Show the complete loop in the demo. |
| 6 | **5 Mock Questions** | 10 | Answer the technical questions in Part C. |

**Say these "insight" sentences during your demo — they directly earn metric 1 and 2 marks:**
- "The most common query types are UI Feedback, Feature Request, and Bug Report."
- "Out of 5,200 queries, 54 are still Open and the rest are Closed."
- "Resolution time is measured as closed time minus created time — this shows support efficiency."

---

## PART C — Prepared answers for the Mock Questions

### Python
**Q: What is a function and why use it?**
> "A function is a reusable block of code that does one job. I use functions like `insert_query()`
> so I can reuse the same logic without rewriting it. It keeps code clean."

**Q: What is a dictionary / list in Python?**
> "A list stores many items in order, like `[1, 2, 3]`. A dictionary stores pairs of
> key and value, like `{'name': 'John'}`. In my project each query comes back as a dictionary."

### SQL / SQLite
**Q: What SQL commands did you use?**
> "`CREATE TABLE` to make tables, `INSERT` to add a query, `SELECT` to read queries,
> and `UPDATE` to close a query (change its status to Closed)."

**Q: What is SQLite and why did you use it?**
> "SQLite is a SQL database built into Python. It stores everything in one file — no server,
> no password needed. The SQL commands are the same as MySQL, so it's easy to run and share."

**Q: How do you filter data in SQL?**
> "With a `WHERE` clause. For example `SELECT * FROM queries WHERE status = 'Open'`
> returns only the open queries."

### Pandas
**Q: What did you use Pandas for?**
> "To read the CSV file with `read_csv()`, clean the data, and show tables and charts in Streamlit.
> I also used it to rename columns and handle empty values."

**Q: What is a DataFrame?**
> "A DataFrame is a table in Pandas — rows and columns, like an Excel sheet inside Python."

### Streamlit
**Q: What is Streamlit?**
> "A Python library that builds web apps using only Python — no HTML or JavaScript.
> I used `st.title()`, `st.text_input()`, `st.button()`, `st.dataframe()` and `st.bar_chart()`."

**Q: How does your app remember a logged-in user?**
> "I use `st.session_state`. Streamlit reruns the script on every click, so I store the login
> info in session state to remember who is logged in and their role."

### datetime & hashlib
**Q: How do you record the time?**
> "With `datetime.now()`. When a query is created I save the current time, and when it is
> closed I save the closed time."

**Q: How are passwords stored safely?**
> "I hash them with SHA-256 using `hashlib`. The real password is never saved — only the
> scrambled version."

---

## PART D — Final checklist before you join the call

- [ ] Laptop charged, internet working
- [ ] Run `streamlit run app.py` **once before** the call to confirm it opens
- [ ] README.md open in a tab (to show for documentation marks)
- [ ] GitHub repo link ready to share
- [ ] This plan + `HOW_TO_PRESENT.md` open on the side
- [ ] Demo logins memorized: `support1/support123`, `client1/client123`
- [ ] Practice the live demo loop once

**You've got this. Stay calm, go slow, and let the working app speak for itself.**
