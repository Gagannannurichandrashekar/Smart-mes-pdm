#!/usr/bin/env python3
"""
Generate realistic predictions for dashboard testing
Creates diverse equipment with varying risk levels
"""
import requests
import json
import random
from datetime import datetime, timedelta
import time

API_BASE = "http://127.0.0.1:8000"

def generate_equipment_data(equipment_id, base_temp=60, base_pressure=120, risk_level="normal"):
    """Generate realistic equipment telemetry data"""
    
    if risk_level == "low":
        temp = base_temp + random.uniform(-5, 5)
        pressure = base_pressure + random.uniform(-10, 10)
        vibration = random.uniform(0.2, 0.4)
        current = random.uniform(45, 50)
        fault_code = "P0"
    elif risk_level == "moderate":
        temp = base_temp + random.uniform(5, 15)
        pressure = base_pressure + random.uniform(10, 30)
        vibration = random.uniform(0.4, 0.6)
        current = random.uniform(50, 55)
        fault_code = random.choice(["P0", "P1"])
    elif risk_level == "high":
        temp = base_temp + random.uniform(15, 25)
        pressure = base_pressure + random.uniform(30, 50)
        vibration = random.uniform(0.6, 0.8)
        current = random.uniform(55, 65)
        fault_code = random.choice(["P1", "P2"])
    else:  # critical
        temp = base_temp + random.uniform(25, 40)
        pressure = base_pressure + random.uniform(50, 80)
        vibration = random.uniform(0.8, 1.0)
        current = random.uniform(65, 75)
        fault_code = random.choice(["P2", "P3"])
    
    # Generate timestamp (spread over last 7 days)
    days_ago = random.uniform(0, 7)
    timestamp = (datetime.now() - timedelta(days=days_ago)).isoformat() + "Z"
    
    return {
        "equipment_id": equipment_id,
        "timestamp": timestamp,
        "runtime_hrs": random.uniform(0, 5000),
        "temp_c": round(temp, 2),
        "vibration_rms": round(vibration, 3),
        "pressure_bar": round(pressure, 2),
        "current_a": round(current, 2),
        "fault_code": fault_code
    }

def generate_predictions():
    """Generate diverse predictions for multiple equipment"""
    
    print("🚀 Generating Realistic Predictions for Dashboard...")
    print("=" * 60)
    
    # Define equipment with different risk profiles
    equipment_configs = [
        # Low risk equipment (healthy)
        ("PRESS-101", "low"),
        ("PRESS-102", "low"),
        ("PRESS-103", "low"),
        ("MOTOR-201", "low"),
        ("MOTOR-202", "low"),
        
        # Moderate risk equipment
        ("PRESS-104", "moderate"),
        ("MOTOR-203", "moderate"),
        ("PUMP-301", "moderate"),
        
        # High risk equipment
        ("PRESS-105", "high"),
        ("MOTOR-204", "high"),
        ("PUMP-302", "high"),
        
        # Critical risk equipment
        ("PRESS-106", "critical"),
        ("MOTOR-205", "critical"),
        ("PUMP-303", "critical"),
    ]
    
    all_predictions = []
    total_equipment = len(equipment_configs)
    
    for idx, (equipment_id, risk_level) in enumerate(equipment_configs, 1):
        print(f"[{idx}/{total_equipment}] Generating predictions for {equipment_id} ({risk_level} risk)...")
        
        # Generate multiple predictions per equipment (simulating time series)
        num_predictions = random.randint(3, 8)
        equipment_predictions = []
        
        for i in range(num_predictions):
            data = generate_equipment_data(equipment_id, risk_level=risk_level)
            equipment_predictions.append(data)
            all_predictions.append(data)
        
        # Send batch for this equipment
        try:
            response = requests.post(
                f"{API_BASE}/predict",
                json={"rows": equipment_predictions},
                timeout=10
            )
            if response.status_code == 200:
                result = response.json()
                risk_dist = result.get("summary", {}).get("risk_distribution", {})
                print(f"  ✅ {num_predictions} predictions sent - Risk: {risk_dist}")
            else:
                print(f"  ⚠️  Status {response.status_code}: {response.text[:100]}")
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        time.sleep(0.2)  # Small delay between requests
    
    print("\n" + "=" * 60)
    print(f"✅ Generated {len(all_predictions)} total predictions")
    print(f"✅ Across {total_equipment} equipment")
    print("\n📊 Check your dashboard: http://127.0.0.1:8000/dashboard")
    print("📈 Check analytics: http://127.0.0.1:8000/analytics")
    
    return len(all_predictions)

if __name__ == "__main__":
    try:
        # Check if server is running
        response = requests.get(f"{API_BASE}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running\n")
            generate_predictions()
        else:
            print("❌ Server not responding properly")
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure it's running:")
        print("   uvicorn api.app:app --reload --port 8000")
    except Exception as e:
        print(f"❌ Error: {e}")

