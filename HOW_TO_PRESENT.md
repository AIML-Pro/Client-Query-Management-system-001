# How to Present This Project (Simple Script for Your Evaluation)

Read this like a story. You don't need to memorize code — just explain what each part does in your own words.

---

## 1. Start with the problem (30 seconds)
> "Companies get a lot of customer support queries. My project is a Client Query Management System.
> Clients can submit their queries, and the support team can track and close them in one place.
> It is built with Python, SQLite, and Streamlit."

---

## 2. Show the 3 parts of the app

**Part A — Login / Register**
> "Every user signs up with a username, password, and a role: Client or Support.
> Passwords are not stored directly — they are hashed with SHA-256 for security.
> Based on the role, the user is sent to the correct page."

**Part B — Client page**
> "A client fills a simple form: email, mobile, query heading, and description.
> When they submit, the system automatically sets the status to 'Open' and saves the created time."

**Part C — Support dashboard**
> "The support team sees total, open, and closed counts at the top.
> There are charts showing Open vs Closed and the most common query types.
> They can filter queries by status and category, and close any open query.
> When they close it, the status becomes 'Closed' and the closed time is saved automatically."

---

## 3. Explain the data (20 seconds)
> "I used a dataset of 5,200 sample queries. It has the email, mobile, heading, description,
> status, created time, and closed time. I cleaned it and loaded it into a SQLite table."

---

## 4. Explain the tech simply
- **Python** → the logic of the app.
- **SQLite** → where all data is stored (a SQL database built into Python, using the `sqlite3` module, no SQLAlchemy).
- **Streamlit** → turns my Python into a website with forms, tables, and charts.
- **Pandas** → reads the CSV and helps show tables and charts.

---

## 5. If they ask "how is the code organized?"
> "I split it into small files so it's easy to read:
> - `config.py` keeps the database settings in one place.
> - `database.py` has all the database functions (login, insert query, close query).
> - `setup_database.py` creates everything and loads the data, run once.
> - `app.py` is the Streamlit website."

---

## 6. Likely questions + simple answers

**Q: Why hash passwords?**
> "So even if someone sees the database, they can't read the real password."

**Q: What is 'Open' and 'Closed'?**
> "Open means the query is not solved yet. Closed means support has resolved it."

**Q: How do you measure support efficiency?**
> "By comparing the created time and closed time — that tells us how long it took to resolve."

**Q: What does the query_heading column do?**
> "It is the category of the query, like 'Login Issue' or 'Billing Problem'. I use it to filter and to make charts."

**Q: Why Streamlit?**
> "It lets me build a web app using only Python, which is perfect since I'm focusing on data skills."

**Q: Why SQLite instead of MySQL?**
> "The project allows any SQL database. I used SQLite because it is built into Python and needs no
> separate server, username, or password — it is a single file. The SQL commands (CREATE, INSERT,
> SELECT, UPDATE) are the same, so the concepts are identical to MySQL, just easier to run and share."

**Q: Is SQLite a real database?**
> "Yes. It is a full SQL database used in many real apps (like phones and browsers). The difference
> is it stores everything in one file instead of running as a separate server."

---

## 7. Live demo order (do this on screen)
1. Run `streamlit run app.py`.
2. Log in as **support1 / support123** → show dashboard, charts, filters.
3. Log out, log in as **client1 / client123** → submit a new query.
4. Log back in as support → show the new query appears, then **close** it.
5. Show the count of Open going down and Closed going up.

That full loop proves the whole system works. 
