from vitals_reporter import generate_vitals, analyze_vitals



# Test case for the generation of vital signs functionality
def test_generate_vitals():
    """
        Given a patient ID that is an active medical user 
        When we pass the user ID to the function "generate_vitals"
        The function returns a dictionary with the patient ID along with its vitals
    """
    
    # Create a fake patient ID and invoke the vital signs generation
    patient_id = "TEST-123"
    data = generate_vitals(patient_id)
    
    # With the received information, perfom some assertions to validate
    assert data["patient_id"] == patient_id
    assert "timestamp" in data 
    assert 55 <= data["heart_rate_bpm"] <= 115
    assert 92.0 <= data["spo2_percent"] <= 100.0
    assert 36.1 <= data["temperature_c"] <= 38.5

# Test case for the analyze vital signs functionality
def test_analyze_vitals():
    """
        Given the vital signs of a patient
        When we give pass this information to the function "analyze_vitals"
        The function must read the information and categorize the patient's status
    """
    
    # 1. Normal Case
    normal_vitals = {"heart_rate_bpm": 75, "spo2_percent": 98.0, "temperature_c": 36.5}
    assert analyze_vitals(normal_vitals) == "NORMAL"
    
    # 2. Warning Case (slightly low oxygen or high temp)
    warning_vitals = {"heart_rate_bpm": 75, "spo2_percent": 95.5, "temperature_c": 36.5}
    assert analyze_vitals(warning_vitals) == "WARNING"
    
    # 3. Critical Case (dangerously low oxygen or high heart rate)
    critical_vitals = {"heart_rate_bpm": 120, "spo2_percent": 90.0, "temperature_c": 39.0}
    assert analyze_vitals(critical_vitals) == "CRITICAL"
    