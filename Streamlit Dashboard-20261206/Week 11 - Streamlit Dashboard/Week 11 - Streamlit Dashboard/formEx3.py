import streamlit as st
st.title("User Registration ")
with st.form("register_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Register")

if submitted:
    st.success(f"Registered {username}.")

import bcrypt

def login(username, password, users):
    hashed = users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if login(username, password, users):
    st.session_state.logged_in = True
    st.rerun()

def require_login():
    if not st.session_state.logged_in:
        st.warning("Please log in to see this page.")
        st.stop()

require_login()
st.title("Protected Dashboard")


from app_model.session import require_login

require_login()
st.title("Data")   
st.session_state.get("logged_in", False)

ok, message = login_user(conn, username, password)
if ok:
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.rerun()
else:
    st.error(message)

import streamlit as st

def require_login():
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first: go to the Home page and log in.")
        st.stop()