import streamlit as st
import pandas as pd
from datetime import datetime
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history

# session init
st.session_state.setdefault("tracker_started", False)

# cache agent
@st.cache_resource
def load_agent():
    return WaterIntakeAgent()

agent = load_agent()

# welcome screen
if not st.session_state.tracker_started:
    st.title("💧 Welcome to AI Water Tracker")
    st.markdown("""
    Track your daily hydration with AI assistance.
    """)

    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.rerun()

else:
    st.title("📊 AI Water Tracker Dashboard")

    # sidebar
    st.sidebar.header("Log Water Intake")
    user_id = st.sidebar.number_input("User ID", min_value=1, step=1)
    intake_ml = st.sidebar.number_input(
        "Water Intake (ml)",
        min_value=0,
        max_value=5000,
        step=100
    )

    if st.sidebar.button("Submit Intake"):
        if intake_ml <= 0:
            st.error("Enter valid intake")
        else:
            log_intake(user_id, intake_ml)
            st.success(f"Logged {intake_ml} ml")

            feedback = agent.analyze_intake(intake_ml)
            st.info(feedback)

    st.markdown("---")

    if st.button("Load History"):
        history = get_intake_history(user_id)

        if history:
            df = pd.DataFrame(history, columns=["Water Intake", "Date"])
            df["Date"] = pd.to_datetime(df["Date"])

            st.dataframe(df)
            st.line_chart(df.set_index("Date"))
        else:
            st.warning("No history found")
