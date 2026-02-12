import requests
import json

# Test register request with a specific user
register_data = {
    "username": "testuser123450",
    "password": "123450"  # Using the password you mentioned
}

try:
    print("Attempting to register new user with password '123450'...")
    register_response = requests.post("http://localhost:8000/auth/register", json=register_data)
    print(f"Register Status Code: {register_response.status_code}")
    print(f"Register Response: {register_response.text}")

    # Now try to login with the new user
    print("\nAttempting to login with the new user...")
    login_data = {
        "username": "testuser123450",
        "password": "123450"
    }
    login_response = requests.post("http://localhost:8000/auth/login", json=login_data)
    print(f"Login Status Code: {login_response.status_code}")
    print(f"Login Response: {login_response.text}")

except Exception as e:
    print(f"Request failed: {e}")