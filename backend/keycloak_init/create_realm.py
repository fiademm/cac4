from keycloak import KeycloakAdmin
from dotenv import load_dotenv
import os
import time

load_dotenv()

# Wait for Keycloak to be ready
KC_URL = os.getenv("KEYCLOAK_URL")
print("Waiting for Keycloak to start...", end="", flush=True)
time.sleep(15)

keycloak_admin = KeycloakAdmin(
    server_url=KC_URL + "/",
    username=os.getenv("KEYCLOAK_ADMIN_USER"),
    password=os.getenv("KEYCLOAK_ADMIN_PASSWORD"),
    realm_name="master",
    verify=True
)

realm_name = os.getenv("REALM_NAME")

# Create realm if it does not exist
realms = [r['realm'] for r in keycloak_admin.get_realms()]
if realm_name not in realms:
    keycloak_admin.create_realm(payload={
        "realm": realm_name,
        "enabled": True
    })
    print(f"\nRealm '{realm_name}' created.")
else:
    print(f"\nRealm '{realm_name}' already exists.")
