import os
import requests
from flask import request

KEYCLOAK_URL = os.getenv("KEYCLOAK_URL", "http://keycloak:8080")
REALM = os.getenv("KEYCLOAK_REALM", "zt-abe")
CLIENT_ID = os.getenv("KEYCLOAK_CLIENT_ID", "backend-client")


def get_access_token():
    # Extract bearer token from Authorization header
    auth = request.headers.get("Authorization", "")
    if auth.startswith("Bearer "):
        return auth.split()[1]
    return None


def introspect_token(token: str) -> dict:
    url = f"{KEYCLOAK_URL}/realms/{REALM}/protocol/openid-connect/token/introspect"
    data = {'token': token, 'client_id': CLIENT_ID}
    resp = requests.post(url, data=data)
    return resp.json() if resp.ok else {}


def require_auth(func):
    def wrapper(*args, **kwargs):
        token = get_access_token()
        if not token:
            return {"error": "Unauthorized"}, 401
        info = introspect_token(token)
        if not info.get("active"):
            return {"error": "Invalid token"}, 401
        return func(*args, **kwargs, user_info=info)
    wrapper.__name__ = func.__name__
    return wrapper