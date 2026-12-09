import httpx

login_paylod = {
    "email": "user@example.com",
    "password": "string"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_paylod)
login_response_data = login_response.json()

print("Login response", login_response_data)
print("Status Code", login_response.status_code)

refresh_paylod = {
    "refreshToken": login_response_data["token"]["refreshToken"]
}

refresh_response = httpx.post("http://localhost:8000/api/v1/authentication/refresh", json=refresh_paylod)
refresh_response_data = refresh_response.json()

print("Refresh response", refresh_response_data)
print("Status Code", refresh_response.status_code)
