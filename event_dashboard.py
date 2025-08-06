import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# App configuration
st.set_page_config(page_title="Event Telemetry Dashboard", layout="wide")

st.title("Live Crowd Telemetry Dashboard")
st.markdown("Simulating real-time crowd, temperature, and noise data for sports/event operations.")

# Sidebar controls
st.sidebar.title("Controls")

zone = st.sidebar.selectbox("Select Sensor Zone", ["Zone A", "Zone B", "Zone C"])
trigger_alerts = st.sidebar.checkbox("Enable Triggers", value=True)

min_crowd = st.sidebar.slider("Min Crowd Count", 0, 200, 50)
max_crowd = st.sidebar.slider("Max Crowd Count", 0, 200, 150)

min_temp = st.sidebar.slider("Min Temperature (°C)", 10, 50, 25)
max_temp = st.sidebar.slider("Max Temperature (°C)", 10, 50, 35)

min_noise = st.sidebar.slider("Min Noise Level (dB)", 30, 120, 50)
max_noise = st.sidebar.slider("Max Noise Level (dB)", 30, 120, 100)

# Alert thresholds
alert_temp = st.sidebar.slider("Temperature Alert Threshold (°C)", 10, 50, 38)
alert_crowd = st.sidebar.slider("Crowd Count Alert Threshold", 0, 200, 180)
alert_noise = st.sidebar.slider("Noise Level Alert Threshold (dB)", 30, 120, 110)

# Data placeholder
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Time", "Zone", "Crowd Count", "Temperature (°C)", "Noise Level (dB)"])

# Simulate new data
current_time = datetime.now().strftime("%H:%M:%S")
new_data = {
    "Time": current_time,
    "Zone": zone,
    "Crowd Count": np.random.randint(min_crowd, max_crowd + 1),
    "Temperature (°C)": np.random.uniform(min_temp, max_temp),
    "Noise Level (dB)": np.random.uniform(min_noise, max_noise)
}
new_df = pd.DataFrame([new_data])
st.session_state.data = pd.concat([st.session_state.data, new_df], ignore_index=True)

# Display live table
st.subheader("Live Sensor Readings")
st.dataframe(st.session_state.data.tail(10).reset_index(drop=True), use_container_width=True)

# Summary analytics
st.subheader("Summary Analytics")
summary = st.session_state.data[["Crowd Count", "Temperature (°C)", "Noise Level (dB)"]].describe()
st.write(summary)

# Alerts section
if trigger_alerts:
    latest = new_data
    alerts = []
    if latest["Temperature (°C)"] > alert_temp:
        alerts.append(f"High Temperature Alert: {latest['Temperature (°C)']:.2f}°C")
    if latest["Crowd Count"] > alert_crowd:
        alerts.append(f"Crowd Overload Alert: {latest['Crowd Count']}")
    if latest["Noise Level (dB)"] > alert_noise:
        alerts.append(f"High Noise Level Alert: {latest['Noise Level (dB)']:.2f} dB")

    if alerts:
        st.subheader("Alert Log")
        for alert in alerts:
            st.warning(alert)

# Auto-refresh every few seconds
time.sleep(1)

