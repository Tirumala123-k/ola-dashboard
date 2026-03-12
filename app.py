import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="OLA Ride Insights Dashboard",
    page_icon="🚕",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("cleaned_ola_dataset.csv")

# Convert time column if exists
try:
    df["Hour"] = pd.to_datetime(df["Time"]).dt.hour
except:
    pass

# ---------------- TITLE ----------------
st.title("🚕 OLA Ride Insights Dashboard")

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("Filters")

vehicle = st.sidebar.multiselect(
    "Vehicle Type",
    df["Vehicle_Type"].unique(),
    default=df["Vehicle_Type"].unique()
)

payment = st.sidebar.multiselect(
    "Payment Method",
    df["Payment_Method"].unique(),
    default=df["Payment_Method"].unique()
)

df = df[
    (df["Vehicle_Type"].isin(vehicle)) &
    (df["Payment_Method"].isin(payment))
]

# ---------------- KPI METRICS ----------------
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Rides", len(df))
col2.metric("Total Revenue", f"₹{int(df['Booking_Value'].sum()):,}")
col3.metric("Average Distance", round(df["Ride_Distance"].mean(), 2))
col4.metric("Average Rating", round(df["Customer_Rating"].mean(), 2))

# Extra KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Successful Rides",
    df[df["Booking_Status"] == "Success"].shape[0]
)

col2.metric(
    "Cancelled by Driver",
    df[df["Booking_Status"] == "Canceled by Driver"].shape[0]
)

col3.metric(
    "Cancelled by Customer",
    df[df["Booking_Status"] == "Canceled by Customer"].shape[0]
)

col4.metric(
    "Driver Not Found",
    df[df["Booking_Status"] == "Driver Not Found"].shape[0]
)

st.markdown("---")

# ---------------- RIDE TREND ----------------
st.subheader("Ride Trend Analysis")

col1, col2 = st.columns(2)

with col1:

    rides = df.groupby("Date")["Booking_ID"].count().reset_index()

    fig = px.line(
        rides,
        x="Date",
        y="Booking_ID",
        title="Ride Volume Over Time"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.pie(
        df,
        names="Booking_Status",
        title="Booking Status Breakdown"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- VEHICLE ANALYSIS ----------------
st.subheader("Vehicle Type Analysis")

col1, col2 = st.columns(2)

with col1:

    distance = df.groupby("Vehicle_Type")["Ride_Distance"].mean().reset_index()

    fig = px.bar(
        distance,
        x="Vehicle_Type",
        y="Ride_Distance",
        color="Vehicle_Type",
        title="Average Distance by Vehicle Type"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    rating = df.groupby("Vehicle_Type")["Customer_Rating"].mean().reset_index()

    fig = px.bar(
        rating,
        x="Vehicle_Type",
        y="Customer_Rating",
        color="Vehicle_Type",
        title="Customer Rating by Vehicle Type"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- REVENUE ANALYSIS ----------------
st.subheader("Revenue Analysis")

col1, col2 = st.columns(2)

with col1:

    payment_data = df.groupby("Payment_Method")["Booking_Value"].sum().reset_index()

    fig = px.bar(
        payment_data,
        x="Payment_Method",
        y="Booking_Value",
        color="Payment_Method",
        title="Revenue by Payment Method"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    vehicle_revenue = df.groupby("Vehicle_Type")["Booking_Value"].sum().reset_index()

    fig = px.bar(
        vehicle_revenue,
        x="Vehicle_Type",
        y="Booking_Value",
        color="Vehicle_Type",
        title="Revenue by Vehicle Type"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- TOP CUSTOMERS ----------------
st.subheader("Top Customers")

top_customers = df.groupby("Customer_ID")["Booking_Value"].sum().reset_index()

top_customers = top_customers.sort_values(
    by="Booking_Value",
    ascending=False
).head(10)

fig = px.bar(
    top_customers,
    x="Customer_ID",
    y="Booking_Value",
    title="Top 10 Customers by Revenue"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- RIDE DISTANCE ----------------
st.subheader("Ride Distance Analysis")

fig = px.histogram(
    df,
    x="Ride_Distance",
    nbins=30,
    title="Ride Distance Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- CANCELLATION ----------------
st.subheader("Cancellation Analysis")

col1, col2 = st.columns(2)

with col1:

    cancel_customer = df["Canceled_Rides_by_Customer"].value_counts().reset_index()
    cancel_customer.columns = ["Reason", "Count"]

    fig = px.bar(
        cancel_customer,
        x="Reason",
        y="Count",
        title="Customer Cancellation Reasons"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    cancel_driver = df["Canceled_Rides_by_Driver"].value_counts().reset_index()
    cancel_driver.columns = ["Reason", "Count"]

    fig = px.bar(
        cancel_driver,
        x="Reason",
        y="Count",
        title="Driver Cancellation Reasons"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- RATINGS ----------------
st.subheader("Ratings Analysis")

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        df,
        x="Driver_Ratings",
        title="Driver Ratings Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.scatter(
        df,
        x="Customer_Rating",
        y="Driver_Ratings",
        title="Customer vs Driver Ratings"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- DATA PREVIEW ----------------
st.markdown("---")
st.subheader("Dataset Preview")

st.dataframe(df.head())