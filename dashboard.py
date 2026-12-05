import streamlit as st
import random
import pandas as pd
from monitor import systems
from incident_manager import (
    incidents,
    create_incident,
    resolve_incident
)

st.set_page_config(
    page_title="Tactical Communication Monitoring",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Tactical Communication Monitoring")
st.caption("Educational Simulation Environment")

if "system_data" not in st.session_state:
    st.session_state.system_data = []

if "tickets" not in st.session_state:
    st.session_state.tickets = []

if st.button("Run System Scan"):
    incidents.clear()
    st.session_state.system_data = []

    for system in systems:
        status = random.choice([
            "ONLINE",
            "ONLINE",
            "DEGRADED",
            "OFFLINE"
        ])

        st.session_state.system_data.append({
            "System": system,
            "Status": status
        })

        if status != "ONLINE":
            priority = (
                "High" if status == "OFFLINE"
                else "Medium"
            )

            create_incident(
                system,
                status,
                priority
            )

    st.session_state.tickets = [
        ticket.copy() for ticket in incidents
    ]

data = st.session_state.system_data
tickets = st.session_state.tickets

if data:
    online = sum(
        item["Status"] == "ONLINE"
        for item in data
    )

    active = sum(
        ticket["status"] == "Open"
        for ticket in tickets
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Systems", len(data))
    col2.metric("Online Systems", online)
    col3.metric("Active Incidents", active)

    st.subheader("System Health")
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

    st.subheader("System Status Overview")
    st.bar_chart(df["Status"].value_counts())

    st.subheader("Incident Management")

    if tickets:
        st.dataframe(
            pd.DataFrame(tickets),
            use_container_width=True
        )

        open_ids = [
            ticket["incident_id"]
            for ticket in tickets
            if ticket["status"] == "Open"
        ]

        if open_ids:
            selected = st.selectbox(
                "Select Incident", open_ids
            )

            if st.button("Resolve Incident"):
                incidents[:] = tickets
                resolve_incident(selected)
                st.session_state.tickets = [
                    ticket.copy()
                    for ticket in incidents
                ]
                st.rerun()
    else:
        st.success("All systems operational.")
else:
    st.info("Click Run System Scan to begin.")

st.divider()
st.caption("Project 5 | Python | ITSM | System Monitoring")
