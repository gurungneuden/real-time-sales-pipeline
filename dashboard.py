import sqlite3
import pandas as pd
import streamlit as st
import time

DB_PATH = "/Users/neudengurung/Desktop/Projects/Orders/realtime_sales_pipeline/orders.db"

st.title("Real-Time Sales Dashboard")
st.caption("Auto-refreshes every 5 seconds")

try:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM orders", conn)
    conn.close()
except Exception as e:
    st.error(f"Could not read database: {e}")
    st.stop()

if df.empty:
    st.warning("No data found in the orders table yet.")
else:
    df["revenue"] = df["price"] * df["quantity"]

    total_sales = df["revenue"].sum()
    total_orders = len(df)
    total_quantity = df["quantity"].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Sales", f"${total_sales:,.2f}")
    col2.metric("Total Orders", total_orders)
    col3.metric("Total Quantity", int(total_quantity))

    st.subheader("Sales by City")
    city_sales = df.groupby("city")["revenue"].sum().sort_values(ascending=False)
    st.bar_chart(city_sales)

    st.subheader("Sales by Category")
    category_sales = df.groupby("product_category")["revenue"].sum().sort_values(ascending=False)
    st.bar_chart(category_sales)

    st.subheader("Recent Orders")
    st.dataframe(df.sort_values("order_time", ascending=False).head(20), use_container_width=True)

    time.sleep(5)
    st.rerun()