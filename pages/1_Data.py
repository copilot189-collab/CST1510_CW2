import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    count_records,
    get_all_records,
    get_columns,
    search_records
)
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    conn.close()
    st.info("The database has no data yet. Run python load_data.py first.")
    st.stop()

# Search
left, right = st.columns([1, 2])

search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_column, search_text)

# Sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)

df = df.sort_values(sort_column, ascending=not largest_first)
# Numeric filter
numeric_columns = [
    c for c in df.select_dtypes("number").columns
    if c != "row_id"
]

if numeric_columns:
    filter_column = st.selectbox("Filter numeric column", numeric_columns)

    values = df[filter_column].dropna()

    if not values.empty:
        minimum = float(values.min())
        maximum = float(values.max())

        if minimum < maximum:
            threshold = st.slider(
                "Minimum value",
                minimum,
                maximum,
                minimum
            )

            df = df[df[filter_column] >= threshold]
# Display data
st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)

conn.close()