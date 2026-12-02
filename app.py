import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import date

# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

FILE = "expenses.csv"

# Load existing expenses
def load_expenses():
    if os.path.exists(FILE):
        try:
            return pd.read_csv(FILE)
        except pd.errors.EmptyDataError:
            pass

    return pd.DataFrame(
        columns=["Date", "Category", "Amount"]
    )

# Save expenses
def save_expenses(df):
    df.to_csv(FILE, index=False)

# Load data
df = load_expenses()

# Dashboard title
st.title("💰 Personal Expense Tracker")
st.write("Manage and analyze your daily expenses.")

st.divider()

# Add Expense Section
st.header("➕ Add New Expense")

with st.form("expense_form"):

    expense_date = st.date_input(
        "Select Date",
        value=date.today()
    )

    category = st.selectbox(
        "Select Category",
        ["Food", "Travel", "Shopping",
         "Education", "Entertainment", "Others"]
    )

    amount = st.number_input(
        "Enter Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    submitted = st.form_submit_button(
        "Add Expense"
    )

    if submitted:

        if amount <= 0:
            st.error("Amount must be greater than zero!")

        else:
            new_expense = pd.DataFrame([{
                "Date": expense_date.strftime("%d-%m-%Y"),
                "Category": category,
                "Amount": amount
            }])

            df = pd.concat(
                [df, new_expense],
                ignore_index=True
            )

            save_expenses(df)

            st.success("Expense added successfully!")
            st.rerun()

st.divider()

# Dashboard Summary
st.header("📊 Expense Dashboard")

total = df["Amount"].sum()

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Expenses", f"₹ {total:.2f}")

with col2:
    st.metric("Number of Expenses", len(df))

st.divider()

# Expense History
st.header("📋 Expense History")

if not df.empty:

    st.dataframe(df, use_container_width=True)

else:
    st.info("No expenses added yet.")

st.divider()

# Category Analysis
st.header("📈 Category-wise Analysis")

if not df.empty:

    category_total = df.groupby(
        "Category"
    )["Amount"].sum()

    st.bar_chart(category_total)

    # Pie Chart
    fig, ax = plt.subplots()

    category_total.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax
    )

    ax.set_ylabel("")

    st.pyplot(fig)
    plt.close(fig)

else:
    st.info("Add expenses to view charts.")

st.divider()

# Delete Expense
st.header("🗑️ Delete Expense")

if not df.empty:

    selected = st.selectbox(
        "Select an expense to delete",
        df.index,
        format_func=lambda i:
        f"{i+1}. {df.loc[i, 'Category']} - ₹{df.loc[i, 'Amount']}"
    )

    if st.button("Delete Selected Expense"):

        df = df.drop(index=selected).reset_index(drop=True)

        save_expenses(df)

        st.success("Expense deleted successfully!")
        st.rerun()

else:
    st.info("No expenses available to delete.")

st.success("Your Expense Tracker is ready!")