import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Customer Intelligence Dashboard", layout="wide")

st.title("📊 Retail Customer Intelligence System")
st.markdown("RFM-based Customer Segmentation using Machine Learning")

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("F:/retail_customer_intelligence/data/processed/final_segmented_customers.csv")
    return df

df = load_data()

# -----------------------------
# KPIs
# -----------------------------
total_customers = len(df)
avg_monetary = df["monetary"].mean()

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Customers", total_customers)

with col2:
    st.metric("Avg Monetary Value", f"{avg_monetary:.2f}")

st.markdown("---")

# -----------------------------
# SEGMENT DISTRIBUTION
# -----------------------------
st.subheader("Customer Segments Distribution")

segment_counts = df["segment"].value_counts().reset_index()
segment_counts.columns = ["segment", "count"]

fig1 = px.pie(segment_counts, names="segment", values="count", hole=0.4)
st.plotly_chart(fig1, use_container_width=True)

# -----------------------------
# SEGMENT BREAKDOWN
# -----------------------------
st.subheader("Segment Breakdown")

fig2 = px.bar(segment_counts, x="segment", y="count", text="count")
st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# RFM INSIGHT
# -----------------------------
st.subheader("RFM Analysis")

fig3 = px.scatter(
    df,
    x="recency",
    y="monetary",
    color="segment",
    title="Recency vs Monetary"
)

st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# FILTER SECTION
# -----------------------------
st.subheader("Filter by Segment")

selected = st.selectbox("Choose Segment", df["segment"].unique())

filtered = df[df["segment"] == selected]

st.write(filtered.head(20))