import requests
import json

# Test login request
login_data = {
    "username": "testuser",
    "password": "testpassword"
}

try:
    response = requests.post("http://localhost:8000/auth/login", json=login_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Request failed: {e}")