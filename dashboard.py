import streamlit as st
import pandas as pd
import plotly.express as px


# Page settingsstreamlit run dashboard.py
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)


# Load data
df = pd.read_csv("sales_data.csv")


# Date conversion

df["Date"] = pd.to_datetime(df["Date"])


# Calculations

df["Profit"] = df["Sales"] - df["Cost"]

df["Profit_Percentage"] = (
    df["Profit"] / df["Sales"]
) * 100


# Title

st.title("Business Sales Performance Dashboard")


# Sidebar Filter

st.sidebar.header("Filter")


region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)


filtered_df = df[
    df["Region"].isin(region)
]


# KPI Cards


total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

orders = filtered_df["Order_ID"].count()

quantity = filtered_df["Quantity"].sum()


col1,col2,col3,col4 = st.columns(4)


col1.metric(
    "Total Sales",
    f"₹ {total_sales:,}"
)

col2.metric(
    "Total Profit",
    f"₹ {total_profit:,}"
)

col3.metric(
    "Orders",
    orders
)

col4.metric(
    "Quantity Sold",
    quantity
)



# Sales Trend

st.subheader(" Sales Trend")


sales_time = (
    filtered_df
    .groupby("Date")["Sales"]
    .sum()
    .reset_index()
)


fig = px.line(
    sales_time,
    x="Date",
    y="Sales",
    markers=True,
    title="Sales Over Time"
)


st.plotly_chart(fig, use_container_width=True)



# Product Analysis


col1,col2 = st.columns(2)


with col1:

    product = (
        filtered_df
        .groupby("Product")["Sales"]
        .sum()
        .reset_index()
    )


    fig1 = px.bar(
        product,
        x="Product",
        y="Sales",
        title="Product Performance"
    )


    st.plotly_chart(
        fig1,
        use_container_width=True
    )



with col2:


    category = (
        filtered_df
        .groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )


    fig2 = px.pie(
        category,
        names="Category",
        values="Sales",
        title="Category Analysis"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# Region Analysis

st.subheader("Region Analysis")


region_sales = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
    .reset_index()
)


fig3 = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    title="Sales By Region"
)


st.plotly_chart(
    fig3,
    use_container_width=True
)



# Table


st.subheader("📋 Detailed Data")

st.dataframe(filtered_df)