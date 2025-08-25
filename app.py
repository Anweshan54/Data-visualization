import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIGURATION ---
# The set_page_config command must be the first Streamlit command used.
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon=":bar_chart:",
    layout="wide"
)

# --- DATA LOADING AND PREPARATION ---
# This function caches the data to improve performance.
@st.cache_data
def load_data():
    # In a real-world scenario, you would load data from a CSV, API, or database.
    # For this example, we'll create a sample DataFrame.
    data = {
        'Month': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
        'Sales': [21500, 23200, 28700, 31450, 35800, 33100, 39250, 45100, 42300, 48900, 52500, 58600],
        'Region': ['North', 'North', 'South', 'South', 'East', 'East', 'West', 'West', 'North', 'South', 'East', 'West'],
        'Product_Category': ['Electronics', 'Apparel', 'Home Goods', 'Electronics', 'Apparel', 'Home Goods', 'Electronics', 'Apparel', 'Home Goods', 'Electronics', 'Apparel', 'Home Goods']
    }
    df = pd.DataFrame(data)
    return df

df = load_data()

# --- UI: SIDEBAR ---
# The sidebar will contain the filters.
st.sidebar.header("Dashboard Filters")

# Region filter
region = st.sidebar.multiselect(
    "Select Region:",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

# Product Category filter
category = st.sidebar.multiselect(
    "Select Product Category:",
    options=df["Product_Category"].unique(),
    default=df["Product_Category"].unique()
)

# Apply filters to the DataFrame
df_selection = df.query(
    "Region == @region & Product_Category == @category"
)

# --- UI: MAIN PAGE ---
st.title("📊 Interactive Sales Dashboard")
st.markdown("##") # A markdown heading for spacing

# --- KEY METRICS ---
total_sales = int(df_selection["Sales"].sum())
average_sale_by_month = round(df_selection["Sales"].mean(), 2)

# Display metrics in columns
left_column, right_column = st.columns(2)
with left_column:
    st.subheader("Total Sales")
    st.subheader(f"US $ {total_sales:,}")
with right_column:
    st.subheader("Average Monthly Sales")
    st.subheader(f"US $ {average_sale_by_month:,}")

st.markdown("---")

# --- VISUALIZATIONS ---

# BAR CHART: Sales by Product Category
sales_by_category = df_selection.groupby(by=["Product_Category"])[["Sales"]].sum().sort_values(by="Sales")
fig_category_sales = px.bar(
    sales_by_category,
    x="Sales",
    y=sales_by_category.index,
    orientation="h",
    title="<b>Sales by Product Category</b>",
    color_discrete_sequence=["#0083B8"] * len(sales_by_category),
    template="plotly_white",
)
fig_category_sales.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis=(dict(showgrid=False))
)

# LINE CHART: Sales Over Time
fig_monthly_sales = px.line(
    df_selection,
    x="Month",
    y="Sales",
    title="<b>Monthly Sales Trend</b>",
    template="plotly_white",
)
fig_monthly_sales.update_layout(
    xaxis=dict(tickmode='linear'),
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis=(dict(showgrid=False)),
)

# Display charts side-by-side
left_chart, right_chart = st.columns(2)
left_chart.plotly_chart(fig_monthly_sales, use_container_width=True)
right_chart.plotly_chart(fig_category_sales, use_container_width=True)


# --- HIDE STREAMLIT STYLE ---
# Optional: Hides the default Streamlit branding
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# --- RAW DATA TABLE ---
st.markdown("### Detailed Data View")
st.dataframe(df_selection)
