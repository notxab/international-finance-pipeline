import streamlit as st
import os
from processing import FinanceProcessor

st.set_page_config(
    page_title="International Financial Dashboard", 
    layout="wide",
    initial_sidebar_state="expanded"
)


st.title("International Financial Dashboard")
st.markdown("Automated pipeline for international expense normalization.")


processor = FinanceProcessor()
default_csv_path = "data/sample_expenses.csv"


st.sidebar.header("Data Configuration")

if os.path.exists(default_csv_path):
    df = processor.process_data(default_csv_path)
    
    total_brl = df['value_brl'].dropna().sum()
    total_items = len(df)
    highest_expense = df['value_brl'].dropna().max()

    col1, col2, col3 = st.columns(3)
    col1.metric(label="Total Normalized (BRL)", value=f"R$ {total_brl:,.2f}")
    col2.metric(label="Transactions", value=str(total_items))
    col3.metric(label="Highest Expense", value=f"R$ {highest_expense:,.2f}")

    st.divider()

    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("Expenses by Category")
        category_data = df.groupby('category')['value_brl'].sum()
        st.bar_chart(category_data)

    with col_right:
        st.subheader("Processed Data")
        st.dataframe(
            df[['date', 'description', 'category', 'original_value', 'currency', 'value_brl']], 
            use_container_width=True
        )
else:
    st.error(f"File not found: {default_csv_path}")