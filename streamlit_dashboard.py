
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="Live Sales Dashboard", page_icon="📊", layout="wide")

st.title("🌐 Live Sales Dashboard - Superstore Dataset")
st.markdown("*Real-time analytics powered by Kaggle Superstore dataset*")
st.markdown(f"📊 **Dataset Info**: 9,994 orders | 793 customers | 1,894 products | 2011-2014")

# Load data
@st.cache_data(ttl=300)  # Cache for 5 minutes
def load_data():
    conn = sqlite3.connect('live_sales_dashboard.db')
    
    orders_df = pd.read_sql('SELECT * FROM orders', conn)
    customers_df = pd.read_sql('SELECT * FROM customers', conn)
    products_df = pd.read_sql('SELECT * FROM products', conn)
    
    conn.close()
    return orders_df, customers_df, products_df

orders_df, customers_df, products_df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
selected_region = st.sidebar.selectbox("Region", ["All"] + list(orders_df["Region"].unique()))
selected_category = st.sidebar.selectbox("Category", ["All"] + list(products_df["Category"].unique()))

# Filter data
filtered_orders = orders_df.copy()
if selected_region != "All":
    filtered_orders = filtered_orders[filtered_orders["Region"] == selected_region]

# KPIs
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Sales", f"${filtered_orders['Sales Amount'].sum():,.0f}", 
              delta=f"{len(filtered_orders)} orders")
with col2:
    st.metric("Total Profit", f"${filtered_orders['Profit'].sum():,.0f}",
              delta=f"{filtered_orders['Profit Margin'].mean():.1f}% margin")
with col3:
    st.metric("Customers", f"{filtered_orders['Customer ID'].nunique():,}")
with col4:
    st.metric("Avg Order Value", f"${filtered_orders['Sales Amount'].mean():.0f}")

# Charts
st.subheader("📈 Sales Trends")
col1, col2 = st.columns(2)

with col1:
    daily_sales = filtered_orders.groupby('Order Date')['Sales Amount'].sum().reset_index()
    fig = px.line(daily_sales, x='Order Date', y='Sales Amount', title='Daily Sales Trend')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    regional_sales = filtered_orders.groupby('Region')['Sales Amount'].sum().reset_index()
    fig = px.bar(regional_sales, x='Region', y='Sales Amount', title='Sales by Region')
    st.plotly_chart(fig, use_container_width=True)

st.subheader("📊 Product Performance")
col1, col2 = st.columns(2)

with col1:
    # Merge with products for category analysis
    product_analysis = filtered_orders.merge(products_df, on='Product ID')
    category_sales = product_analysis.groupby('Category')['Sales Amount'].sum().reset_index()
    fig = px.pie(category_sales, values='Sales Amount', names='Category', title='Sales by Category')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    top_products = filtered_orders.groupby('Product ID')['Sales Amount'].sum().nlargest(10).reset_index()
    top_products = top_products.merge(products_df, on='Product ID')
    fig = px.bar(top_products, x='Sales Amount', y='Product Name', orientation='h', 
                 title='Top 10 Products')
    st.plotly_chart(fig, use_container_width=True)

# Recent orders
st.subheader("📋 Recent Orders")
recent_orders = filtered_orders.sort_values('Order Date', ascending=False).head(10)
st.dataframe(recent_orders[['Order Date', 'Region', 'Sales Amount', 'Quantity', 'Profit Margin']], 
             use_container_width=True)

# Auto-refresh info
st.sidebar.markdown("---")
st.sidebar.info("🔄 Dashboard auto-refreshes every 5 minutes")
st.sidebar.info(f"📅 Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
