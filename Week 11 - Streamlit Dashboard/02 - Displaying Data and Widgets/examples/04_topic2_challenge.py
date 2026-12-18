import pandas as pd
import streamlit as st

st.title("Network Monitoring Dashboard")

# Section 1 - DataFrame
df = pd.DataFrame({
    "name": ["Router 1", "Switch 1", "Access Point 1"],
    "type": ["router", "switch", "access point"],
    "open_issues": [5, 2, 0]
})

st.dataframe(df)

# Section 2 - Status messages
flagged_count = len(df[df["open_issues"] > 0])

st.metric("Flagged devices", flagged_count)

if flagged_count == 0:
    st.success("All systems normal")
else:
    st.warning(f"{flagged_count} devices need attention")

# Section 3 - Slider filter
threshold = st.slider("Open issues threshold", 0, 5, 0)

st.dataframe(df[df["open_issues"] > threshold])

# Section 4 - Text search
search = st.text_input("Search by name")

st.dataframe(
    df[df["name"].str.contains(search, case=False, regex=False)]
)

# Topic 2 Challenge
st.divider()
st.subheader("Combined filters")

options = ["all"] + sorted(df["type"].unique())
chosen = st.selectbox("Choose device type", options)
minimum = st.slider("Minimum open issues", 0, 5, 0)

filtered = df.copy()

if chosen != "all":
    filtered = filtered[filtered["type"] == chosen]

filtered = filtered[filtered["open_issues"] >= minimum]

st.metric("Matching rows", len(filtered))
st.dataframe(filtered)