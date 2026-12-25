"""
pages/3_Manage.py - Week 11: add, update, and delete rows in the database.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage")
conn = connect_database()

# 1. Add
st.subheader("Add a new row")
with st.form("add_form", clear_on_submit=True):
    country = st.text_input("Country")
    continent = st.text_input("Continent")
    cases = st.number_input("Cases", min_value=0, step=1)
    deaths = st.number_input("Deaths", min_value=0, step=1)
    recovered = st.number_input("Recovered", min_value=0, step=1)
    tests = st.number_input("Tests", min_value=0, step=1)
    population = st.number_input("Population", min_value=0, step=1)
    active = st.number_input("Active", min_value=0, step=1)
    if st.form_submit_button("Add row"):
        if not country.strip() or not continent.strip():
            st.error("Country and continent cannot be empty.")
        else:
            new_row = {
                "country": country.strip(),
                "continent": continent.strip(),
                "cases": int(cases),
                "deaths": int(deaths),
                "recovered": int(recovered),
                "tests": int(tests),
                "population": int(population),
                "active": int(active),
            }
            add_record(conn, new_row)
            st.success(f"Added {country.strip()}.")
            st.rerun()

# 2. Update & Delete
st.subheader("Update or delete an existing row")
df = get_all_records(conn)
if df.empty:
    st.info("No rows in the table yet.")
    conn.close()
    st.stop()

labels = [f"#{r.row_id} — {r.country} ({r.continent})" for r in df.itertuples()]
ids = list(df["row_id"])
selected_id = st.selectbox("Pick a row", ids, format_func=lambda i: labels[ids.index(i)])
row = df[df["row_id"] == selected_id].iloc[0]

editable_cols = [c for c in get_columns(conn) if c != "row_id"]
col_to_edit = st.selectbox("Column to update", editable_cols)
current_val = row[col_to_edit]

with st.form("update_form"):
    if isinstance(current_val, (int, float)) and not isinstance(current_val, bool):
        new_val = st.number_input(f"New {col_to_edit}", step=1, value=int(current_val or 0))
    else:
        new_val = st.text_input(f"New {col_to_edit}", value=str(current_val or ""))
    if st.form_submit_button("Save change"):
        update_record(conn, int(selected_id), col_to_edit, new_val)
        st.success(f"Updated {col_to_edit} on row {selected_id}.")
        st.rerun()

if st.button("Delete this row", type="secondary"):
    deleted = delete_record(conn, int(selected_id))
    if deleted:
        st.success(f"Deleted row {selected_id}.")
        st.rerun()

conn.close()
