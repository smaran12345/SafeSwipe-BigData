import streamlit as st
import pandas as pd
import json
import time
import plotly.express as px

FILE_PATH = "/app/data/fraud_log.json"

st.set_page_config(page_title="SafeSwipe Monitor", layout="wide")
st.title("💳 SafeSwipe: Real-Time Transaction Monitor")

def load_data():
    data = []
    try:
        with open(FILE_PATH, 'r') as f:
            for line in f:
                try:
                    data.append(json.loads(line))
                except:
                    continue
    except FileNotFoundError:
        return pd.DataFrame()
    
    if not data:
        return pd.DataFrame()
        
    return pd.DataFrame(data)

# Auto-refresh loop
placeholder = st.empty()

while True:
    df = load_data()
    
    with placeholder.container():
        if df.empty:
            st.warning("Waiting for transactions...")
        else:
            # Metrics
            total_trans = len(df)
            fraud_trans = len(df[df['status'] == 'FRAUD'])
            total_money = df['amount'].sum()
            
            kpi1, kpi2, kpi3 = st.columns(3)
            kpi1.metric("Total Transactions", total_trans)
            kpi2.metric("Fraud Alerts 🚨", fraud_trans, delta_color="inverse")
            kpi3.metric("Total Volume ($)", f"${total_money:,}")

            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Transaction Volume by Category")
                fig_cat = px.bar(df, x='category', y='amount', color='status', 
                                 title="Spending per Category", color_discrete_map={"NORMAL": "blue", "FRAUD": "red"})
                st.plotly_chart(fig_cat, use_container_width=True)
            
            with col2:
                st.subheader("Recent Activity Log")
                st.dataframe(df.tail(10)[['id', 'category', 'amount', 'status']].sort_index(ascending=False))

    time.sleep(2)