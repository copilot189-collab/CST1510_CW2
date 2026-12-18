import streamlit as st

st.title("Repository Monitoring Dashboard")

st.write("Welcome to my repository monitoring dashboard.")
st.write("This application displays and monitors repository data.")

# Step 2 - Display order
st.write("First line")
st.write("Second line")
st.write("Third line")

# Step 3 - Rerun model
value = st.slider("Select a value", 0, 100, 50)
st.write("Selected value:", value)