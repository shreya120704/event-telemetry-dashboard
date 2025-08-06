# Event Telemetry Dashboard

## 📌 Project Overview

A real-time event monitoring dashboard built using Streamlit that simulates and visualizes telemetry data such as crowd count, temperature, and noise levels across different venue zones. This project showcases foundational skills in operations analytics, UI design, and rapid prototyping.

---

## 🎯 Key Features

- **Simulated Real-Time Data Generation**: Live feed of randomized data for:
  - Crowd Count
  - Temperature (in °C)
  - Noise Level (in dB)
- **User Controls via Sidebar**:
  - Zone Selector (Zone A, B, etc.)
  - Threshold Sliders for each parameter
  - Toggle for enabling/disabling alerts
- **Data Visualization**:
  - Real-time line charts for all telemetry variables
  - Summary statistics: min, max, and average
- **Alert System**:
  - Custom alerts triggered on parameter thresholds
  - Clean, scrollable alert log displayed in dashboard

---

## 🧰 Tech Stack

- **Language**: Python 3.13
- **Libraries**:
  - `streamlit` – Interactive UI and real-time dashboard
  - `pandas` – Data handling and summaries
  - `numpy` – Randomized simulation of data

---

## 🗂️ Project Structure

```
EventTelemetryProject/
├── event_dashboard.py     # Main Streamlit app
├── event_log.csv          # Auto-generated log file
└── README.md              # Project documentation
```

---

## 🚀 How to Run

1. Open terminal or command prompt
2. Navigate to the folder:
   ```bash
   cd path/to/EventTelemetryProject
   ```
3. Run the app using Streamlit:
   ```bash
   streamlit run event_dashboard.py
   ```

---

## 🧠 Use Case Insight

Live event operations often rely on environmental and crowd telemetry to manage logistics and safety. This project emulates how operators monitor these metrics, adjust parameters, and trigger alerts in real time, much like control rooms in sports venues, concerts, or public gatherings.

---

## ✅ Outcome

This project serves as a micro-portfolio piece demonstrating your ability to:

- Build functional, interactive dashboards
- Translate operational needs into tech tools
- Apply real-world logic to simulated environments
