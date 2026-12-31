import streamlit as st
import pandas as pd
import os

from filters import apply_filters
from charts import render_charts

st.set_page_config(
    page_title="Global Superstore Dashboard",
    page_icon="📊",
    layout="wide"
)

DATA_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data",
    "global_superstore_cleaned.csv"
)

@st.cache_data
def load_data(path):
    data = pd.read_csv(path)
    data["Order Date"] = pd.to_datetime(data["Order Date"], errors="coerce")
    data["Ship Date"] = pd.to_datetime(data["Ship Date"], errors="coerce")
    return data

df = load_data(DATA_PATH)

st.title("🌍 Global Superstore Analytics Dashboard")

st.markdown(
    "An interactive business intelligence dashboard for analyzing "
    "global sales, profits, customers and product performance."
)

st.divider()

filtered_df = apply_filters(df)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

st.subheader("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")

st.divider()

render_charts(filtered_df)

with st.expander("View Filtered Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

st.divider()

st.caption("Global Superstore Data Visualization Project | Exploratory Data Analysis")