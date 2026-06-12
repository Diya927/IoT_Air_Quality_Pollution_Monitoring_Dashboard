# IoT-Based Air Quality & Pollution Monitoring Dashboard

## 📌 Project Overview
This project is an industry-oriented, internet-connected environmental monitoring platform designed to measure, analyze, and visualize real-time air pollution metrics. The system tracks ambient gaseous indicators, temperature, and relative humidity. Data is acquired using an embedded microcontroller subsystem, parsed using localized threshold-containment algorithms, and securely transmitted to a live cloud telemetry dashboard infrastructure.

## ⚠️ Problem Statement
Rapid urbanization and industrial emissions have made localized air pollution a critical public health concern. Traditional monitoring systems are costly and lack public transparency. This project delivers a cost-effective, easily deployable IoT architecture capable of providing continuous cloud data telemetry and localized acoustic safety overrides to mitigate risk in real time.

## 🧱 Project Architecture & Workflow
```text
Air Quality Sensors (MQ135, DHT22) 
              ↓ 
 ESP32 Microcontroller Subsystem 
              ↓ 
Threshold Analysis & Category Evaluation 
              ↓ 
Cloud Data Stream Upload (ThingSpeak API) 
              ↓ 
Live Dashboard Visualization & Local Acoustic Alerts (Buzzer)
```

---

## 📸 System Implementation Gallery

### 1. Virtual Hardware Circuit Layout
The system design utilizes an ESP32 connected via explicit GPIO lines to a DHT22 climate module, an analog variable gas slider, and an acoustic piezo alarm buzzer.
![Circuit Layout](images/01_circuit_wiring.png)

### 2. Live Firmware Execution & Microcontroller Boot
The embedded application code features a non-blocking `millis()` architecture to ensure immediate hardware polling while processing internet-bound data streams.
![Wokwi Execution Console](images/05_wokwi_execution.png)

### 3. Real-Time Cloud Telemetry Dashboard
Sensor values are structured and dispatched using HTTP REST API methods to channel charts on ThingSpeak for persistent timeline tracking.
![ThingSpeak Cloud Dashboard](images/03_cloud_dashboard_view1.png)
![ThingSpeak Cloud Dashboard 2](images/03_cloud_dashboard_view2.png)

### 4. Local Python Backup Automation Pipeline
A secondary Python-driven simulation script is included to generate fallback environmental data logs locally on a machine, auto-exporting data reports and tables.
![Python Terminal Processing](images/02_python_terminal.png)

### 5. Automated Environmental Trend Reports
The data processing engine automatically renders high-resolution analytical trend charts mapping structural gas index and temperature deviations.
![Matplotlib Report Charts](outputs/pollution_analysis_report.png)

### 6. CSV Database Logging Backend
All continuous datastreams are persistently structured and preserved in standard comma-delimited formats to secure chronological records.
![Excel CSV Log Proof](images/06_csv_log_proof.png)

---

## 🎛️ System Features
- **Real-Time Sampling**: Concurrent monitoring of ambient gases, heat coefficients, and humidity.
- **Non-Blocking Logic**: Microcontroller uses elapsed timer differentials (`millis()`) to keep safety hardware responsive during cloud handshakes.
- **Cloud Metrics Pipeline**: Field charting over an online server telemetry framework.
- **Edge Analytics**: Onboard boundary checks mapping data into standard environmental index pools.

## 📊 Analytical Status Scale
- **0 - 100**: Good | System Stable | Alert Inactive
- **101 - 250**: Moderate | System Guarded | Alert Inactive
- **251 - 380**: Poor | Warning State | Intermittent Buzzer Beep
- **381+**: Hazardous | Danger State | Continuous Alarm Tone

## 🚀 Execution Guide

### A. Core Firmware Deployment (Wokwi Workspace)
1. Open the circuit design layout workspace in the simulator.
2. Ensure the `DHT sensor library` and MathWorks `ThingSpeak` libraries are installed via the Library Manager tab.
3. Configure the credential stubs inside `sketch.ino` with your unique channel number and Write API key:
   ```cpp
   unsigned long myChannelNumber = YOUR_CHANNEL_NUMBER;
   const char* myWriteAPIKey = "YOUR_THINGSPEAK_WRITE_API_KEY";
   ```
4. Click the execution play button to run the system.

### B. Analytical Script Execution (Python Engine)
1. Navigate into your local project directory.
2. Install the necessary analytical graph modules: `pip install matplotlib`
3. Execute the data logger engine script: `python main.py`

## 📁 Repository Directory Structure
```text
IoT-Air-Quality-Pollution-Monitoring-Dashboard/
│
├── arduino_code/          # Contains sketch.ino (ESP32 C++ firmware)
├── python_simulation/     # Contains main.py (Local analytics script)
├── dashboard/             # Contains readme_dashboard.txt (Live dashboard links)
├── data/                  # Contains air_quality_log.csv data logs
├── outputs/               # Contains pollution_analysis_report.png data graphs
├── images/                # Contains all 6 system proof-of-work screenshots
└── README.md              # Comprehensive core technical manual
```
