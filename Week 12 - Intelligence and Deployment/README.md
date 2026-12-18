# CST1510 CW2 – Data Management Application

## Project Overview

This application is a Python-based data management system developed using Streamlit and SQLite. It allows users to register, log in, view, search, analyse and manage records through an interactive interface.

## Dataset Source

The dataset was retrieved from the following source:

https://api.github.com/orgs/python/repos

## Features

- User registration and authentication.
- Secure password hashing.
- SQLite database storage.
- Data searching and filtering.
- Interactive dashboard.
- Adding, updating and deleting records.
- AI assistant integration.
- Automated testing using pytest.

## Installation and Setup

Run the following commands from the project directory:

```bash
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
python -m streamlit run main.py
```

## AI Assistant

To enable the AI assistant, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and enter a valid Groq API key.

The private secrets file must never be uploaded to GitHub.

The AI assistant supports a missing-key fallback. Live AI responses have not been verified because of provider authentication issues.

## Automated Testing

Run the following command:

```bash
python -m pytest tests/test_project.py -v
```

The tests cover authentication, database operations, data summaries and simulated AI responses.

## Project Structure

| File or folder | Purpose |
|---|---|
| main.py | Main application |
| app_model/ | Database and application logic |
| pages/ | Streamlit application pages |
| DATA/ | Dataset and local database |
| tests/ | Automated tests |
| fetch_data.py | Retrieves dataset |
| load_data.py | Loads records into SQLite |
| requirements.txt | Python dependencies |