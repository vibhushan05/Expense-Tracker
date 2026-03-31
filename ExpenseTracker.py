import streamlit as st
import pandas as pd
from datetime import date

# Page Configuration
st.set_page_config(page_title="Personal Budget Tracker", page_icon="💰")

# Title
st.title("💰 Personal Budget Tracker")

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Section Header
st.subheader("Add a New Expense")

# Input Fields
expense_date = st.date_input("Date", value=date.today())
expense_item = st.text_input("Expense Item")
amount_spent = st.text_input("Amount Spent (RM)")

# Submit Button
if st.button("Add Expense"):
    try:
        amount = float(amount_spent)
        if amount < 0:
            raise ValueError("Negative amount")

        if expense_item.strip() == "":
            st.error("⚠️ Expense item cannot be empty.")
        else:
            st.session_state.expenses.append({
                "Date": expense_date.strftime("%Y-%m-%d"),
                "Expense Item": expense_item,
                "Amount Spent (RM)": f"{amount:.2f}"
            })
            st.success(f"✅ Expense '{expense_item}' added successfully!")

    except ValueError:
        st.error("❌ Please enter a valid positive number for Amount Spent.")

# Expense Summary
st.subheader("Expense Summary")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    st.table(df)

    # Calculate Total
    total = sum(float(item["Amount Spent (RM)"]) for item in st.session_state.expenses)
    st.markdown(f"### **Total Expenses: RM {total:.2f}**")
else:
    st.info("No expenses recorded yet.")