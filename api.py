import requests

API_BASE_URL = "https://api.talentum.network/v1"
auth_token = None

def set_auth_token(token: str):
    global auth_token
    auth_token = token

def _headers():
    headers = {"Content-Type": "application/json"}
    if auth_token:
        headers["Authorization"] = f"Bearer {auth_token}"
    return headers

def login(email: str, password: str):
    url = f"{API_BASE_URL}/auth/login"
    payload = {"email": email, "password": password}
    res = requests.post(url, json=payload, headers=_headers())
    token = res.json().get("token")
    if token:
        set_auth_token(token)
    return res.json()

def get_services():
    url = f"{API_BASE_URL}/services"
    res = requests.get(url, headers=_headers())
    return res.json()
