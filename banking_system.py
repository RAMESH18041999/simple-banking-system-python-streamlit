import streamlit as st
from datetime import datetime

st.title("💰 Simple Banking System ")

# ---------- Initialize session state ----------
if "balance" not in st.session_state:
    st.session_state.balance = 0.0

if "transactions" not in st.session_state:
    st.session_state.transactions = []   # list of dicts


def add_transaction(tx_type, amount):
    st.session_state.transactions.append({
        "type": tx_type,
        "amount": amount,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


# ---------- Current Balance ----------
st.subheader(f"Current Balance: ₹ {st.session_state.balance:.2f}")

# ---------- Choose Action ----------
action = st.radio(
    "Select action",
    ["Deposit", "Withdraw", "View Transactions"]
)

# ---------- Deposit ----------
if action == "Deposit":
    amount = st.number_input("Enter amount to deposit", min_value=0.0, step=100.0)

    if st.button("Deposit"):
        st.session_state.balance += amount
        add_transaction("Deposit", amount)
        st.success(f"Deposited ₹ {amount:.2f}")
        st.info(f"New balance: ₹ {st.session_state.balance:.2f}")

# ---------- Withdraw ----------
elif action == "Withdraw":
    amount = st.number_input("Enter amount to withdraw", min_value=0.0, step=100.0)

    if st.button("Withdraw"):
        if amount > st.session_state.balance:
            st.error("Insufficient balance!")
        else:
            st.session_state.balance -= amount
            add_transaction("Withdraw", amount)
            st.success(f"Withdrew ₹ {amount:.2f}")
            st.info(f"New balance: ₹ {st.session_state.balance:.2f}")

# ---------- View Transactions ----------
else:
    st.subheader("Transaction History")

    if not st.session_state.transactions:
        st.write("No transactions yet.")
    else:
        # Display as table
        import pandas as pd
        df = pd.DataFrame(st.session_state.transactions)
        st.dataframe(df)
