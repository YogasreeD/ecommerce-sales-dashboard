
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =====================================
# E-COMMERCE SALES DASHBOARD
# =====================================

st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Excel Results
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(
    BASE_DIR,
    "ecommerce_analysis_results.xlsx"
)

@st.cache_data
def load_data():
    summary = pd.read_excel(file_path, sheet_name="Sales Summary")
    category = pd.read_excel(file_path, sheet_name="Category Sales")
    city = pd.read_excel(file_path, sheet_name="City Sales")
    product = pd.read_excel(file_path, sheet_name="Product Sales")
    payment = pd.read_excel(file_path, sheet_name="Payment Analysis")
    monthly = pd.read_excel(file_path, sheet_name="Monthly Revenue")

    return summary, category, city, product, payment, monthly

try:
    summary, category, city, product, payment, monthly = load_data()
except Exception as e:
    st.error(f"Unable to load Excel data: {e}")
    st.stop()

# Get KPI values
def get_metric(name):
    result = summary.loc[
        summary["Metric"].astype(str).str.strip().str.lower()
        == name.lower(),
        "Value"
    ]

    if not result.empty:
        return pd.to_numeric(result.iloc[0], errors="coerce")

    return 0

revenue = get_metric("Total Revenue")
profit = get_metric("Total Profit")
orders = get_metric("Total Orders")
quantity = get_metric("Total Quantity")

# =====================================
# DASHBOARD TITLE
# =====================================

st.title("📊 E-COMMERCE SALES DASHBOARD")
st.markdown("### Sales Performance & Business Analysis")
st.divider()

# =====================================
# KPI CARDS
# =====================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{revenue:,.2f}")
c2.metric("Total Profit", f"₹{profit:,.2f}")
c3.metric("Total Orders", f"{orders:,.0f}")
c4.metric("Total Quantity", f"{quantity:,.0f}")

st.divider()

# =====================================
# SIDEBAR FILTERS
# =====================================

st.sidebar.title("Dashboard Filters")

if "Category" in category.columns:
    categories = ["All"] + sorted(
        category["Category"].dropna().astype(str).unique().tolist()
    )
    selected_category = st.sidebar.selectbox(
        "Select Category", categories
    )
else:
    selected_category = "All"

if "City" in city.columns:
    cities = ["All"] + sorted(
        city["City"].dropna().astype(str).unique().tolist()
    )
    selected_city = st.sidebar.selectbox(
        "Select City", cities
    )
else:
    selected_city = "All"

# =====================================
# MONTHLY REVENUE
# =====================================

st.subheader("1. Monthly Revenue Analysis")

if {"Month", "Total_Revenue"}.issubset(monthly.columns):
    fig1 = px.line(
        monthly,
        x="Month",
        y="Total_Revenue",
        markers=True,
        title="Monthly Revenue Trend"
    )
    st.plotly_chart(fig1, use_container_width=True)

st.divider()

# =====================================
# CATEGORY SALES
# =====================================

st.subheader("2. Category-wise Sales Analysis")

category_data = category.copy()

if selected_category != "All":
    category_data = category_data[
        category_data["Category"].astype(str) == selected_category
    ]

fig2 = px.bar(
    category_data,
    x="Category",
    y="Total_Revenue",
    color="Category",
    title="Revenue by Category"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# =====================================
# CITY SALES
# =====================================

st.subheader("3. City-wise Sales Analysis")

city_data = city.copy()

if selected_city != "All":
    city_data = city_data[
        city_data["City"].astype(str) == selected_city
    ]

fig3 = px.bar(
    city_data,
    x="City",
    y="Total_Revenue",
    color="City",
    title="Revenue by City"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# =====================================
# PRODUCT SALES
# =====================================

st.subheader("4. Top Product Sales")

top_products = product.sort_values(
    "Total_Revenue", ascending=False
).head(10)

fig4 = px.bar(
    top_products,
    x="Product",
    y="Total_Revenue",
    title="Top 10 Products by Revenue"
)

st.plotly_chart(fig4, use_container_width=True)

st.divider()

# =====================================
# PAYMENT ANALYSIS
# =====================================

st.subheader("5. Payment Mode Analysis")

fig5 = px.pie(
    payment,
    names="Payment_Mode",
    values="Total_Revenue",
    title="Revenue by Payment Mode",
    hole=0.4
)

st.plotly_chart(fig5, use_container_width=True)

st.divider()

# =====================================
# REVENUE VS PROFIT
# =====================================

st.subheader("6. Revenue vs Profit")

comparison = pd.DataFrame({
    "Metric": ["Revenue", "Profit"],
    "Amount": [revenue, profit]
})

fig6 = px.bar(
    comparison,
    x="Metric",
    y="Amount",
    color="Metric",
    title="Total Revenue vs Total Profit"
)

st.plotly_chart(fig6, use_container_width=True)

# =====================================
# DATA TABLE
# =====================================

st.divider()

st.subheader("Sales Summary Table")

st.dataframe(summary, use_container_width=True)

st.success("E-Commerce Dashboard Loaded Successfully!")

st.caption("Created using Python, Pandas, Plotly and Streamlit")
