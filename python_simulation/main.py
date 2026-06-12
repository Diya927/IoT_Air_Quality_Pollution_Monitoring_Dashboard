import csv
import random
import time
from datetime import datetime
import matplotlib.pyplot as plt

# Configuration parameters aligned with tutor roadmap
LOG_FILE = "air_quality_log.csv"
SIMULATION_STEPS = 10  

def calculate_aqi_status(gas_index):
    if gas_index <= 100:
        return "Good", 1
    elif gas_index <= 250:
        return "Moderate", 2
    elif gas_index <= 380:
        return "Poor", 3
    else:
        return "Hazardous", 4

print("🚀 Starting IoT Air Quality Virtual Python Simulation...")

timestamps = []
gas_readings = []
temp_readings = []

# Phase 8: Data Logging implementation
with open(LOG_FILE, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Gas Index (MQ135)", "Temperature (C)", "Humidity (%)", "Status Category", "Alert Triggered"])

    for i in range(1, SIMULATION_STEPS + 1):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        simulated_gas = random.randint(30, 480) 
        simulated_temp = round(random.uniform(22.0, 38.0), 1)
        simulated_humidity = round(random.uniform(40.0, 85.0), 1)
        
        status, severity_level = calculate_aqi_status(simulated_gas)
        alert_triggered = "YES" if severity_level >= 3 else "NO"
        
        timestamps.append(f"T{i}")
        gas_readings.append(simulated_gas)
        temp_readings.append(simulated_temp)
        
        writer.writerow([now, simulated_gas, simulated_temp, simulated_humidity, status, alert_triggered])
        print(f"[{now}] Data Point #{i} -> Gas: {simulated_gas} ppm ({status}) | Temp: {simulated_temp}C | Alert: {alert_triggered}")
        time.sleep(0.5) 

print(f"\n💾 Phase 8 Done! Log file saved successfully to '{LOG_FILE}'.")

# Phase 9: Report / Visualization Generation
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.plot(timestamps, gas_readings, marker='o', color='crimson', linewidth=2)
plt.title("Gas Concentration Profile")
plt.ylabel("Gas Index (PPM)")
plt.grid(True)

plt.subplot(1, 2, 2)
plt.bar(timestamps, temp_readings, color='teal')
plt.title("Temperature Index Profile")
plt.ylabel("Temperature (C)")
plt.grid(axis='y')

plt.tight_layout()
plt.savefig("pollution_analysis_report.png")
print("📊 Phase 9 Done! Analytical trend chart saved as 'pollution_analysis_report.png'.")
plt.show()