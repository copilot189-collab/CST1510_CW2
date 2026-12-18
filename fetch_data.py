"""Fetch Python organisation repositories and save them to DATA/raw.csv."""

from pathlib import Path

import pandas as pd
import requests

URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}
RECORDS_KEY = None

RENAME = {
    "stargazers_count": "stars",
}
KEEP = [
    "name",
    "description",
    "language",
    "stars",
    "forks",
    "open_issues",
    "created_at",
    "updated_at",
]
MUST_HAVE = ["name", "stars"]

RAW_FILE = Path(__file__).resolve().parent / "DATA" / "raw.csv"


def get_data(url, params):
    """Return the API response as Python data."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the records into a pandas DataFrame."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Rename columns, keep the chosen fields and clean missing values."""
    df = df.rename(columns=RENAME)
    df = df[KEEP].dropna(subset=MUST_HAVE).copy()
    df["language"] = df["language"].fillna("Unknown")
    return df


def save_data(df, path):
    """Create the output folder and save the table as a CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)