import pandas as pd
import streamlit as st
from rapidfuzz import process, fuzz
import os

# ---------- Load Excel ----------
excel_path = os.path.join(os.getcwd(), "CPAAS data.xlsx")
xls = pd.ExcelFile(excel_path)

# ---------- Function to search data ----------
def search_data(sheet_name, query=None):
    df = pd.read_excel(xls, sheet_name=sheet_name)

    if query:
        # Fuzzy match each column for the query
        mask = pd.Series(False, index=df.index)
        for col in df.columns:
            matches = df[col].astype(str).apply(lambda x: fuzz.partial_ratio(query.lower(), x.lower()))
            mask = mask | (matches > 70)  # 70% match threshold
        df = df[mask]

    return df

# ---------- Streamlit App ----------
st.title("🤖 Local Excel Chatbot")

# Input query
query = st.text_input("Ask something about your Excel data:")

# Select sheet
sheet_name = st.selectbox("Select Sheet", xls.sheet_names)

# Display results
if query and sheet_name:
    results = search_data(sheet_name, query)
    if not results.empty:
        st.write(results)
    else:
        st.write("No matching data found.")
