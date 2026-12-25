# CST1510 Coursework 2

Streamlit web application featuring user authentication, SQLite storage, data exploration, interactive charts, CRUD management, and an optional Ask AI page[cite: 5].

## Run It

```powershell
py -m pip install -r requirements.txt
py fetch_data.py
py load_data.py
py -m streamlit run main.py


## Project Structure

```text
CST1510_CW2/
├── DATA/
│   └── raw.csv
├── app_model/
│   ├── __init__.py
│   ├── ai.py
│   ├── db.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   └── users.py
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── tests/
│   └── test_project.py
├── .gitignore
├── fetch_data.py
├── load_data.py
├── main.py
├── README.md
└── requirements.txt
