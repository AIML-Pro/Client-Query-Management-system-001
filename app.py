# app.py
# -----------------------------------------------------------
# This is the MAIN file. It builds the website using Streamlit.
# Run it with:  streamlit run app.py
#
# The app has 3 screens:
#   1) Login / Register screen (for everyone)
#   2) Client screen  -> submit a new query
#   3) Support screen -> view, filter and close queries + see simple charts
# -----------------------------------------------------------

import pandas as pd
import streamlit as st

import database as db  # our own database functions from database.py


# Set the browser tab title and a wide layout
st.set_page_config(page_title="Client Query Management System", layout="wide")


# -----------------------------------------------------------
# SESSION STATE
# Streamlit forgets variables on every click, so we use
# st.session_state to REMEMBER if a user is logged in.
# -----------------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""


def logout():
    """Reset everything so the user goes back to the login screen."""
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""


# -----------------------------------------------------------
# SCREEN 1: LOGIN / REGISTER
# -----------------------------------------------------------
def login_screen():
    st.title("Client Query Management System")
    st.write("Please log in or create an account to continue.")

    # Two tabs: one for Login, one for Register
    login_tab, register_tab = st.tabs(["Login", "Register"])

    # ---- LOGIN TAB ----
    with login_tab:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")
        role = st.selectbox("Role", ["Client", "Support"], key="login_role")

        if st.button("Login"):
            if db.check_login(username, password, role):
                # Save the login details so other screens know who is here
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = role
                st.success("Login successful! Loading your page...")
                st.rerun()  # refresh the page to show the correct screen
            else:
                st.error("Wrong username, password, or role. Please try again.")

    # ---- REGISTER TAB ----
    with register_tab:
        new_username = st.text_input("Choose a username", key="reg_user")
        new_password = st.text_input("Choose a password", type="password", key="reg_pass")
        new_role = st.selectbox("I am a", ["Client", "Support"], key="reg_role")

        if st.button("Create account"):
            if new_username == "" or new_password == "":
                st.warning("Please fill in both username and password.")
            elif db.register_user(new_username, new_password, new_role):
                st.success("Account created! Go to the Login tab to sign in.")
            else:
                st.error("That username is already taken. Please pick another.")


# -----------------------------------------------------------
# SCREEN 2: CLIENT PAGE (submit a new query)
# -----------------------------------------------------------
def client_screen():
    st.title("Submit a New Query")
    st.write(f"Logged in as **{st.session_state.username}** (Client)")

    # A form groups all inputs and submits them together on one click
    with st.form("new_query_form"):
        mail_id = st.text_input("Email ID")
        mobile_number = st.text_input("Mobile Number")
        query_heading = st.text_input("Query Heading (short title)")
        query_description = st.text_area("Query Description (explain your problem)")

        submitted = st.form_submit_button("Submit Query")

        if submitted:
            # Simple check that nothing important is empty
            if mail_id == "" or query_heading == "" or query_description == "":
                st.warning("Please fill in email, heading and description.")
            else:
                db.insert_query(mail_id, mobile_number, query_heading, query_description)
                st.success("Your query has been submitted! Our support team will help you soon.")


# -----------------------------------------------------------
# SCREEN 3: SUPPORT DASHBOARD (view, filter, close, charts)
# -----------------------------------------------------------
def support_screen():
    st.title("Support Team Dashboard")
    st.write(f"Logged in as **{st.session_state.username}** (Support)")

    # ---- Top numbers: total / open / closed ----
    total, open_count, closed_count = db.get_counts()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Queries", total)
    col2.metric("Open Queries", open_count)
    col3.metric("Closed Queries", closed_count)

    st.divider()

    # ---- Simple charts for insights ----
    st.subheader("Insights")
    all_queries = db.get_queries()          # get everything, no filter
    df = pd.DataFrame(all_queries)          # put it in a table (DataFrame)

    if not df.empty:
        chart_col1, chart_col2 = st.columns(2)

        # Chart 1: how many Open vs Closed
        with chart_col1:
            st.write("Open vs Closed")
            st.bar_chart(df["status"].value_counts())

        # Chart 2: most common query types (categories)
        with chart_col2:
            st.write("Most Common Query Types")
            st.bar_chart(df["query_heading"].value_counts())

    st.divider()

    # ---- Filters ----
    st.subheader("View and Manage Queries")
    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:
        status_filter = st.selectbox("Filter by Status", ["All", "Open", "Closed"])
    with filter_col2:
        categories = ["All"] + db.get_categories()
        category_filter = st.selectbox("Filter by Category", categories)

    # Get the queries that match the chosen filters
    queries = db.get_queries(status_filter, category_filter)
    result_df = pd.DataFrame(queries)

    st.write(f"Showing {len(result_df)} queries")
    st.dataframe(result_df, use_container_width=True)

    st.divider()

    # ---- Close an open query ----
    st.subheader("Close an Open Query")
    open_queries = db.get_queries(status_filter="Open")

    if len(open_queries) == 0:
        st.info("There are no open queries right now.")
    else:
        # Build a readable list like:  12 - Login Issue (user@mail.com)
        options = {
            f'{q["query_id"]} - {q["query_heading"]} ({q["mail_id"]})': q["query_id"]
            for q in open_queries
        }
        chosen_label = st.selectbox("Select a query to close", list(options.keys()))

        if st.button("Close this query"):
            chosen_id = options[chosen_label]
            db.close_query(chosen_id)
            st.success(f"Query {chosen_id} has been closed.")
            st.rerun()  # refresh so the numbers and lists update


# -----------------------------------------------------------
# MAIN: decide which screen to show
# -----------------------------------------------------------

# A logout button in the sidebar (only when logged in)
if st.session_state.logged_in:
    st.sidebar.write(f"User: {st.session_state.username}")
    st.sidebar.write(f"Role: {st.session_state.role}")
    if st.sidebar.button("Logout"):
        logout()
        st.rerun()

# Show the right screen based on login status and role
if not st.session_state.logged_in:
    login_screen()
elif st.session_state.role == "Client":
    client_screen()
elif st.session_state.role == "Support":
    support_screen()
