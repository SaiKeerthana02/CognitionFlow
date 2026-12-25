import streamlit as st
import requests
import pandas as pd

API_BASE = "https://cognitionflow-1.onrender.com"

st.set_page_config(page_title="CognitionFlow — Agent Assist", layout="wide")

st.title("CognitionFlow: Cognitive Process Automation")
st.caption("AI-Powered Business Exception Detection, Policy Verification (RAG) & Human-in-the-Loop Approval")

# Fetch live data safely
try:
    orders = requests.get(f"{API_BASE}/orders", timeout=30).json()
    exceptions = requests.get(f"{API_BASE}/exceptions", timeout=30).json()
    logs = requests.get(f"{API_BASE}/audit-logs", timeout=30).json()
except Exception:
    st.error("Backend server (Render) wake up avtundi or reachable ledu. 30 seconds aagi page refresh cheyi.")
    st.stop()

# KPI Metrics Bar
pending_count = sum(1 for e in exceptions if e["status"] == "PENDING")
approved_count = sum(1 for e in exceptions if e["status"] == "APPROVED")
rejected_count = sum(1 for e in exceptions if e["status"] == "REJECTED")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Orders", len(orders))
m2.metric("Pending Exceptions", pending_count)
m3.metric("Approved", approved_count)
m4.metric("Rejected", rejected_count)

st.divider()

# Action Bar
if st.button("Detect New Exceptions", type="primary"):
    res = requests.post(f"{API_BASE}/exceptions/detect", timeout=60).json()
    st.success(res.get("message", "Scan complete!"))
    st.rerun()

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "Exceptions & Approval (Agent Assist)",
    "Simulate New Order",
    "Orders",
    "Audit Trail"
])

with tab1:
    st.subheader("Detected Business Exceptions")
    if not exceptions:
        st.info("No exceptions found. Click 'Detect New Exceptions' above.")
    else:
        for exc in exceptions:
            with st.container(border=True):
                c1, c2 = st.columns([3, 1])
                with c1:
                    st.markdown(f"**Exception #{exc['id']}** — Order ID: `{exc['order_id']}` | Type: `{exc['exception_type']}`")
                    st.write(f"**AI Policy Recommendation:** {exc['ai_recommendation']}")
                    st.write(f"**Status:** `{exc['status']}`")
                with c2:
                    if exc["status"] == "PENDING":
                        if st.button("Approve", key=f"app_{exc['id']}", type="primary"):
                            requests.post(f"{API_BASE}/exceptions/{exc['id']}/approve", timeout=30)
                            st.rerun()
                        if st.button("Reject", key=f"rej_{exc['id']}"):
                            requests.post(f"{API_BASE}/exceptions/{exc['id']}/reject", timeout=30)
                            st.rerun()

with tab2:
    st.subheader("Create Test Order (Demo Simulator)")
    with st.form("new_order_form"):
        cust = st.text_input("Customer Name", value="Ananya Reddy")
        prod = st.selectbox("Product", ["Laptop Pro", "Wireless Mouse", "Mechanical Keyboard"])
        pay = st.selectbox("Payment Status", ["PAID", "PENDING"])
        submitted = st.form_submit_button("Create Order", type="primary")
        if submitted:
            res = requests.post(f"{API_BASE}/orders", json={
                "customer_name": cust,
                "product_name": prod,
                "payment_status": pay,
                "order_status": "PROCESSING"
            }, timeout=30)
            if res.status_code == 200:
                st.success(f"Order #{res.json()['order_id']} created! Ippudu 'Detect New Exceptions' click cheyi.")
                st.rerun()

with tab3:
    st.subheader("Current Orders")
    if orders:
        st.dataframe(pd.DataFrame(orders), use_container_width=True)

with tab4:
    st.subheader("Audit Logs")
    if logs:
        st.dataframe(pd.DataFrame(logs), use_container_width=True)
    else:
        st.info("No audit logs yet.")
