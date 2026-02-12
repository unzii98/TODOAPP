import requests
import json

# Test register request first
register_data = {
    "username": "apitestuser",
    "password": "apitestpassword"
}

try:
    print("Attempting to register user...")
    register_response = requests.post("http://localhost:8000/auth/register", json=register_data)
    print(f"Register Status Code: {register_response.status_code}")
    print(f"Register Response: {register_response.text}")
    
    # Now try to login
    print("\nAttempting to login user...")
    login_data = {
        "username": "apitestuser",
        "password": "apitestpassword"
    }
    login_response = requests.post("http://localhost:8000/auth/login", json=login_data)
    print(f"Login Status Code: {login_response.status_code}")
    print(f"Login Response: {login_response.text}")
    
except Exception as e:
    print(f"Request failed: {e}")