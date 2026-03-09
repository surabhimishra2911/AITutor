import requests
import json

BASE_URL = "http://127.0.0.1:5050"

def test_sync():
    device_id = "test-device-multi-subject-777"
    
    print(f"1. Saving profile with multiple subjects for {device_id}...")
    profile_data = {
        "deviceId": device_id,
        "email": "test-multi@example.com",
        "board": "CBSE",
        "classLevel": 10,
        "subject": "Mathematics",
        "selectedSubjects": ["Mathematics", "Science", "English"]
    }
    
    resp = requests.post(f"{BASE_URL}/api/profile", json=profile_data)
    print(f"Save response: {resp.status_code}, {resp.text}")
    
    print("\n2. Fetching profile back...")
    resp = requests.get(f"{BASE_URL}/api/profile?deviceId={device_id}")
    if resp.status_code == 200:
        data = resp.json()
        print(f"Fetched Subjects: {data.get('selectedSubjects')}")
        if data.get('selectedSubjects') == ["Mathematics", "Science", "English"]:
            print("SUCCESS: Multiple subjects correctly persisted and returned.")
        else:
            print(f"FAILURE: Expected 3 subjects, got {len(data.get('selectedSubjects', []))}")
    else:
        print(f"Error fetching: {resp.status_code}, {resp.text}")

if __name__ == "__main__":
    try:
        test_sync()
    except Exception as e:
        print(f"Connection failed: {e}")
        print("Make sure the backend is running on port 5050.")
