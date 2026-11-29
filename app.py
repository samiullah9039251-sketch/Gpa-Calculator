import streamlit as st
from db import init_db, signup_user, login_user

# ڈیٹا بیس کو انیشلائز کریں
init_db()

# سیشن اسٹیٹ ویری ایبلز
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = ""

if not st.session_state.logged_in:
    st.title("GPA Calculator - Login / Signup")
    mode = st.radio("Select option:", ["Login", "Signup"])
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if mode == "Signup":
        if st.button("Create Account"):
            ok, msg = signup_user(username, password)
            if ok:
                st.success(msg)
            else:
                st.error(msg)
    else:
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.current_user = username.strip()
                st.rerun()
            else:
                st.error("Invalid username or password.")
else:
    # سائیڈ بار میں لاگ آؤٹ بٹن اور یوزر کا نام
    st.sidebar.write(f"Logged in as: **{st.session_state.current_user}**")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = ""
        st.rerun()

    # GPA کیلکولیٹر کا اصل کوڈ
    st.title("GPA Calculator")

    subjects = st.number_input("How many subjects?", min_value=1, max_value=15, value=5, step=1)
    total_points = 0.0
    total_credits = 0.0

    for i in range(int(subjects)):
        col1, col2 = st.columns(2)
        with col1:
            marks = st.number_input(f"Subject {i+1} Marks (out of 100)", min_value=0.0, max_value=100.0, value=80.0, step=1.0, key=f"marks_{i}")
        with col2:
            credits = st.number_input(f"Subject {i+1} Credit Hours", min_value=0.5, max_value=6.0, value=3.0, step=0.5, key=f"credits_{i}")

        # گریڈ پوائنٹس کا حساب
        if marks >= 85:
            gp = 4.0
        elif marks >= 80:
            gp = 3.7
        elif marks >= 75:
            gp = 3.3
        elif marks >= 70:
            gp = 3.0
        elif marks >= 65:
            gp = 2.7
        elif marks >= 60:
            gp = 2.3
        elif marks >= 55:
            gp = 2.0
        elif marks >= 50:
            gp = 1.0
        else:
            gp = 0.0

        total_points += gp * credits
        total_credits += credits

    if st.button("Calculate GPA"):
        if total_credits > 0:
            gpa = total_points / total_credits
            st.success(f"Your GPA is: {gpa:.2f}")
        else:
            st.error("Please enter valid credit hours.")