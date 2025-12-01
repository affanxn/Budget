import streamlit as st
import pandas as pd

st.set_page_config(page_title="Budget 2014–2025", layout="wide")

# Load CSV file
df = pd.read_csv("Budget 2014-2025.csv")

# Custom CSS styling
st.markdown("""
<style>
body {
    background-color: #f5f5f5;
}
.container {
    padding: 20px;
    background: white;
    border-radius: 10px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.15);
}
h1 {
    color: #264d73 !important;
    text-align: center;
}
table {
    font-size: 16px;
}
thead th {
    background-color: #264d73 !important;
    color: white !important;
}
tbody tr:nth-child(even) {
    background-color: #e8f1ff !important;
}
tbody tr:hover {
    background-color: #d2e4ff !important;
}
</style>
""", unsafe_allow_html=True)

# App layout
st.markdown("<div class='container'>", unsafe_allow_html=True)

st.title("Budget Report 2014–2025")

st.markdown("### Table View")
st.table(df)

st.markdown("</div>", unsafe_allow_html=True)
