
import streamlit as st
import pandas as pd
from src.database import get_database_connection

# Page configuration
st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Dashboard title
st.title("🛒 E-Commerce Analytics Dashboard")
st.write("Business performance overview")

# Database connection
@st.cache_data(ttl=60)
def load_business_metrics():

    engine = get_database_connection()

    query = """
    SELECT
        SUM("TotalSales") AS total_revenue,
        COUNT(DISTINCT "InvoiceNo") AS total_orders,
        COUNT(DISTINCT "CustomerID") AS total_customers
    FROM online_retail
    WHERE "CustomerID" IS NOT NULL
    """

    try:
        df = pd.read_sql_query(query, engine)
        return df
    finally:
        engine.dispose()


# Load metrics
try:
    metrics = load_business_metrics()

    total_revenue = metrics["total_revenue"].iloc[0]
    total_orders = metrics["total_orders"].iloc[0]
    total_customers = metrics["total_customers"].iloc[0]

    # Business overview
    st.header("📊 Business Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"£{total_revenue:,.2f}"
    )

    col2.metric(
        "Total Orders",
        f"{total_orders:,.0f}"
    )

    col3.metric(
        "Total Customers",
        f"{total_customers:,.0f}"
    )

except Exception as error:
    st.error(f"Unable to load business metrics: {error}")

# -----------------------------------
# Revenue by Country
# -----------------------------------

st.header("🌍 Revenue by Country")

@st.cache_data(ttl=60)
def load_country_revenue():

    engine = get_database_connection()

    query = """
    SELECT
        "Country",
        SUM("TotalSales") AS revenue
    FROM online_retail
    GROUP BY "Country"
    ORDER BY revenue DESC
    LIMIT 10
    """

    try:
        df = pd.read_sql_query(query, engine)
        return df
    finally:
        engine.dispose()


try:
    country_data = load_country_revenue()

    import plotly.express as px

    fig = px.bar(
        country_data,
        x="revenue",
        y="Country",
        orientation="h",
        title="Top 10 Countries by Revenue",
        labels={
            "revenue": "Revenue (£)",
            "Country": "Country"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Revenue (£)",
        yaxis_title="Country"
    )

    st.plotly_chart(fig, use_container_width=True)

except Exception as error:
    st.error(f"Unable to load country revenue: {error}")


# -----------------------------------
# Monthly Revenue Trend
# -----------------------------------

st.header("📈 Monthly Revenue Trend")


@st.cache_data(ttl=60)
def load_monthly_revenue():

    engine = get_database_connection()

    query = """
    SELECT
        DATE_TRUNC(
            'month',
            TO_TIMESTAMP("InvoiceDate", 'YYYY-MM-DD HH24:MI:SS')
        ) AS month,
        SUM("TotalSales") AS revenue
    FROM online_retail
    GROUP BY month
    ORDER BY month
    """

    try:
        df = pd.read_sql_query(query, engine)
        return df
    finally:
        engine.dispose()


try:
    monthly_data = load_monthly_revenue()

    fig = px.line(
        monthly_data,
        x="month",
        y="revenue",
        title="Monthly Revenue Over Time",
        labels={
            "month": "Month",
            "revenue": "Revenue (£)"
        },
        markers=True
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (£)",
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

except Exception as error:
    st.error(f"Unable to load monthly revenue: {error}")


# -----------------------------------
# Top 10 Products by Revenue
# -----------------------------------

st.header("🏆 Top 10 Products by Revenue")


@st.cache_data(ttl=60)
def load_top_products():

    engine = get_database_connection()

    query = """
    SELECT
        "StockCode",
        "Description",
        SUM("TotalSales") AS revenue
    FROM online_retail
    GROUP BY "StockCode", "Description"
    ORDER BY revenue DESC
    LIMIT 10
    """

    try:
        df = pd.read_sql_query(query, engine)
        return df
    finally:
        engine.dispose()


try:
    product_data = load_top_products()

    product_data["Product"] = (
        product_data["Description"].fillna("Unknown")
        + " ("
        + product_data["StockCode"].astype(str)
        + ")"
    )

    fig = px.bar(
        product_data,
        x="revenue",
        y="Product",
        orientation="h",
        title="Top 10 Products by Total Revenue",
        labels={
            "revenue": "Revenue (£)",
            "Product": "Product"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Revenue (£)",
        yaxis_title="Product"
    )

    st.plotly_chart(fig, use_container_width=True)

except Exception as error:
    st.error(f"Unable to load top products: {error}")


# -----------------------------------
# AI-Powered Business Assistant
# -----------------------------------

st.header("🤖 AI Business Assistant")

st.write(
    "Ask questions about your e-commerce data "
    "using your local AI model (Qwen3 4B)."
)

user_question = st.text_input(
    "Ask your business question:",
    placeholder="e.g. Which country generates the highest revenue?"
)

if st.button("Ask AI"):

    if user_question.strip():

        from src.ai_agent import ask_database, explain_results

        with st.spinner("AI is analysing your data..."):

            try:
                results = ask_database(user_question)

                st.subheader("📊 Database Results")
                # Format customer IDs without decimal places
                if "CustomerID" in results.columns:
                    results["CustomerID"] = (
                        results["CustomerID"].astype("Int64")
                    )

                # Format monetary values in GBP
                for column in results.columns:
                    if column.lower() in [
                        "totalspending",
                        "revenue",
                        "totalsales"
                    ]:
                        results[column] = results[column].apply(
                            lambda value: f"£{value:,.2f}"
                        )

                st.dataframe(results, use_container_width=True)

                st.subheader("💡 AI Business Explanation")

                explanation = explain_results(
                    user_question,
                    results
                )

                st.write(explanation)

            except Exception as error:
                st.error(f"AI Assistant Error: {error}")

    else:
        st.warning("Please enter a question first.")
