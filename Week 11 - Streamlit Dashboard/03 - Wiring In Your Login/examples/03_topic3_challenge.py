import streamlit as st
import bcrypt

st.title("Registration and Login")

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    # Registration form
    with st.form("challenge_register"):
        new_username = st.text_input("Register username")
        new_password = st.text_input(
            "Register password", type="password"
        )
        registered = st.form_submit_button("Register")

    if registered:
        if not new_username or not new_password:
            st.error("Please complete both fields.")
        elif new_username in st.session_state.users:
            st.error("Username already exists.")
        elif len(new_password.encode()) > 72:
            st.error("Password is too long.")
        else:
            hashed = bcrypt.hashpw(
                new_password.encode(), bcrypt.gensalt()
            )
            st.session_state.users[new_username] = hashed
            st.success("Registration successful.")

    # Login form
    with st.form("challenge_login"):
        username = st.text_input("Login username")
        password = st.text_input(
            "Login password", type="password"
        )
        submitted = st.form_submit_button("Login")

    if submitted:
        hashed = st.session_state.users.get(username)

        if (
            hashed is not None
            and len(password.encode()) <= 72
            and bcrypt.checkpw(password.encode(), hashed)
        ):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Invalid username or password.")

    st.stop()

# Protected content
st.success(f"Welcome, {st.session_state.username}!")
st.write("You have accessed the protected dashboard.")

if st.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.pop("username", None)
    st.rerun()