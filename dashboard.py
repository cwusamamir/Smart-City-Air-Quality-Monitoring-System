import streamlit as st
import pandas as pd
import snowflake.connector
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Smart City AQI Dashboard", layout="wide")

conn = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema="ANALYTICS"
)

query = "SELECT * FROM CITY_DAILY"

df = pd.read_sql(query, conn)

st.title("🌍 Smart City Air Quality Dashboard")

st.metric("Cities", len(df))
st.metric("Highest AQI", round(df["MAX_AQI"].max(),2))
st.metric("Average AQI", round(df["AVG_AQI"].mean(),2))

st.subheader("City Data")
st.dataframe(df, use_container_width=True)

st.subheader("Average AQI")

st.bar_chart(df.set_index("CITY")["AVG_AQI"])

st.subheader("Average PM2.5")

st.bar_chart(df.set_index("CITY")["AVG_PM25"])

st.subheader("Reading Count")

st.bar_chart(df.set_index("CITY")["READING_COUNT"])