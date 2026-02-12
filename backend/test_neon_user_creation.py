import requests
import json

# Test register request with a new user
register_data = {
    "username": "testuser_neon",
    "password": "testpassword123"
}

try:
    print("Attempting to register new user in Neon DB...")
    register_response = requests.post("http://localhost:8000/auth/register", json=register_data)
    print(f"Register Status Code: {register_response.status_code}")
    print(f"Register Response: {register_response.text}")

    # Now try to login with the new user
    print("\nAttempting to login new user...")
    login_data = {
        "username": "testuser_neon",
        "password": "testpassword123"
    }
    login_response = requests.post("http://localhost:8000/auth/login", json=login_data)
    print(f"Login Status Code: {login_response.status_code}")
    print(f"Login Response: {login_response.text}")

except Exception as e:
    print(f"Request failed: {e}")