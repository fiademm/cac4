from keycloak import KeycloakAdmin
from dotenv import load_dotenv
import os

load_dotenv()

KC_URL = os.getenv("KEYCLOAK_URL")
realm = os.getenv("REALM_NAME")
client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
redirect_uris = os.getenv("REDIRECT_URIS").split(",")

keycloak_admin = KeycloakAdmin(
    server_url=KC_URL + "/",
    username=os.getenv("KEYCLOAK_ADMIN_USER"),
    password=os.getenv("KEYCLOAK_ADMIN_PASSWORD"),
    realm_name="master",
    verify=True
)

# Switch to target realm
keycloak_admin.realm_name = realm

clients = keycloak_admin.get_clients()
if not any(c['clientId'] == client_id for c in clients):
    keycloak_admin.create_client(payload={
        "clientId": client_id,
        "secret": client_secret,
        "enabled": True,
        "redirectUris": redirect_uris,
        "publicClient": False,
        "protocol": "openid-connect"
    })
    print(f"Client '{client_id}' created in realm '{realm}'.")
else:
    print(f"Client '{client_id}' already exists.")
