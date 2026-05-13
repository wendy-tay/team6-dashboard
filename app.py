import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

print(f"🟢 Rerun at: {datetime.now()}")

DATA_PATH = "./data/output.csv"

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    return df

df = load_data(DATA_PATH)
filtered_df = df.copy()

# Define the file path
file_path = "./data/unique_categories.csv"
# Validate that the file exists before reading
if not os.path.exists(file_path):
    raise FileNotFoundError(f"CSV file not found at: {file_path}")
# Load the CSV into a DataFrame
df_catMaster = pd.read_csv(file_path)
# Display the first few rows
#print(df_catMaster.head())

st.set_page_config(page_title="Team 6 Dashboard", layout="wide")

st.title("Team 6 Dashboard")
st.caption("Members : Jin Sheng, Zhi Qiang, Huey Ping, Chee Peng, Martin, Caelen, Wendy")

#st.header("Dashboard Overview")
st.subheader("Business Objective : To propose the most efficient way to channel funds for training")
st.subheader("Target Users : Skillsfuture Development Agencies / SWDA")
st.markdown("""
- Channel subsidies to target the correct industies to fill the talent gaps.
- Focus on the Job Categories with most vacancies. 
""")

#st.write(f"Rows loaded: {len(df):,} | Columns: {len(df.columns)}")
#st.dataframe(df.head(20), width="stretch")


st.sidebar.header("Filters")
unique_categories = sorted(df_catMaster["category"])
selected_cats = st.sidebar.multiselect("category", unique_categories, default=[])

if selected_cats:
    #filtered_df = filtered_df[filtered_df["categories"].isin(selected_cats)]
    
    # 1. Join your list into a regex pattern: "cat1|cat2|cat3"
    pattern = '|'.join(selected_cats)
    # 2. Use str.contains with that pattern
    filtered_df = filtered_df[filtered_df["categories"].str.contains(pattern, case=False, na=False)]


#st.header("Filtered Results")
st.write(f"Matching rows: {len(filtered_df):,} | Columns: {len(filtered_df.columns)}")
st.dataframe(filtered_df.head(20), width="stretch")