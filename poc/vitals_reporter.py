import random
import os
import json
import time
from datetime import datetime
from tabulate import tabulate # Third-party dependency

# Function used to generated a mock of some patient's vital information
def generate_vitals(patient_id: str) -> dict:
    """Generates simulated health vitals for a patient."""
    heart_rate = random.randint(55, 115)
    spo2 = round(random.uniform(92.0, 100.0), 1)
    temperature = round(random.uniform(36.1, 38.5), 1)
    
    return {
        "timestamp": datetime.now().isoformat(),
        "patient_id": patient_id,
        "heart_rate_bpm": heart_rate,
        "spo2_percent": spo2,
        "temperature_c": temperature
    }

# Function used to receive the vitals sign info and categorize it
def analyze_vitals(vitals: dict) -> str:
    """Analyzes the vitals and returns a status classification."""
    hr = vitals["heart_rate_bpm"]
    spo2 = vitals["spo2_percent"]
    temp = vitals["temperature_c"]
    
    if spo2 < 94.0 or hr > 110 or hr < 50 or temp > 38.0:
        return "CRITICAL"
    elif spo2 < 96.0 or hr > 100 or temp > 37.5:
        return "WARNING"
    return "NORMAL"

# Function used to save the report information in a persistent json file
def save_report(report_data: dict) -> str:
    "Saves the report data as a JSON file in the configured output directory"
    # Look for the OUTPUT_DIR env var, fallback to local './output/' 
    output_dir = os.environ.get("OUTPUT_DIR", "./output")
    os.makedirs(output_dir, exist_ok=True)
    
    patient_id = report_data["patient_id"]
    file_path = os.path.join(output_dir, f"report_{patient_id}.json")
    
    with open(file_path, "w") as f:
        json.dump(report_data, f, indent=4)
    
    return file_path

# Main function that orchestrates everything
def main():
    # Get the needed information from the ENV variables, or use the fallback
    patient_id = os.environ.get("PATIENT_ID", "PATIENT-99")
    num_readings = int(os.environ.get("NUM_READINGS", "15"))
    interval = int(os.environ.get("READING_INTERVAL", "2")) # seconds
    
    print(f"🏥 Starting vitals monitoring session for Patient: {patient_id}")
    print(f"📋 Collecting {num_readings} readings at {interval}-second intervals...\n")
    
    # Main cycle that mocks a vital sign device, used during a small period of time
    readings = []
    for i in range(1, num_readings + 1):
        vitals = generate_vitals(patient_id)
        status = analyze_vitals(vitals)
        
        # Add the status to the dict
        vitals["status"] = status
        readings.append(vitals)
        
        print(f"Reading #{i}/{num_readings}: HR={vitals['heart_rate_bpm']} SpO2={vitals['spo2_percent']}% Temp={vitals['temperature_c']}°C -> {status}")
        
        if i < num_readings:
            time.sleep(interval)
            
    # Calculate some summary stats for the report
    avg_hr = sum(r["heart_rate_bpm"] for r in readings) / len(readings)
    min_spo2 = min(r["spo2_percent"] for r in readings)
    overall_status = "CRITICAL" if any(r["status"] == "CRITICAL" for r in readings) else (
        "WARNING" if any(r["status"] == "WARNING" for r in readings) else "NORMAL"
    )
    
    # Give the final format to the report before saving
    report = {
        "patient_id": patient_id,
        "monitored_at": datetime.now().isoformat(),
        "overall_status": overall_status,
        "metrics_summary": {
            "average_heart_rate": round(avg_hr, 1),
            "minimum_spo2": min_spo2
        },
        "readings": readings
    }
    
    # 1. Print the pretty table to console
    table_data = [
        [r["timestamp"].split("T")[1][:8], r["heart_rate_bpm"], f"{r['spo2_percent']}%", f"{r['temperature_c']}°C", r["status"]]
        for r in readings
    ]
    print("\n" + tabulate(table_data, headers=["Time", "Heart Rate", "SpO2", "Temp", "Status"], tablefmt="grid"))
    print(f"\nOverall Patient Condition: {overall_status}")
    
    # 2. Save the report to JSON
    saved_path = save_report(report)
    print(f"💾 Report saved successfully to: {saved_path}\n")


if __name__ == "__main__":
    main()