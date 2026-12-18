import streamlit as st

# 1. Widgets return their current value
name = st.text_input("Your name")
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["router", "switch", "access point"])

st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")

# 2. Moving a widget reruns the entire script
if st.button("Scan now"):
    st.write("Scanning...")

# 3. Increasing counter
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)

# TRY IT 1 - Checkbox
checked = st.checkbox("Enable monitoring")
st.write("Checkbox checked:", checked)

# TRY IT 2 - Decreasing counter
if "decrease_count" not in st.session_state:
    st.session_state.decrease_count = 0

if st.button("Subtract one"):
    st.session_state.decrease_count -= 1

st.write("Decreasing total:", st.session_state.decrease_count)

# TRY IT 3 - Explanation
# A normal Python variable resets on every rerun,
# whereas st.session_state preserves its value between reruns.
# Topic 1 Challenge
st.divider()
st.subheader("Topic 1 Challenge")

username = st.text_input("Enter your name", key="challenge_name")

if "challenge_count" not in st.session_state:
    st.session_state.challenge_count = 0

if st.button("Click me"):
    st.session_state.challenge_count += 1

st.write("Your name:", username)
st.write("Button clicks:", st.session_state.challenge_count)\