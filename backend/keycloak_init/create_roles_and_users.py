from keycloak import KeycloakAdmin
from dotenv import load_dotenv
import os

load_dotenv()

KC_URL = os.getenv("KEYCLOAK_URL")
realm = os.getenv("REALM_NAME")

keycloak_admin = KeycloakAdmin(
    server_url=KC_URL + "/",
    username=os.getenv("KEYCLOAK_ADMIN_USER"),
    password=os.getenv("KEYCLOAK_ADMIN_PASSWORD"),
    realm_name="master",
    verify=True
)

keycloak_admin.realm_name = realm

# 1. Create roles
for role in ["admin", "user"]:
    existing_roles = [r['name'] for r in keycloak_admin.get_realm_roles()]
    if role not in existing_roles:
        keycloak_admin.create_realm_role({"name": role})
        print(f"Role '{role}' created.")
    else:
        print(f"Role '{role}' already exists.")

# 2. Create users
users = [
    {"username": "alice", "email": "alice@example.com", "roles": ["admin"]},
    {"username": "bob",   "email": "bob@example.com",   "roles": ["user"]}
]

for u in users:
    if not keycloak_admin.get_user_id(u["username"]):
        user_id = keycloak_admin.create_user({
            "username": u["username"],
            "email": u["email"],
            "enabled": True,
            "credentials": [{"type": "password", "value": "Password123!", "temporary": False}]
        })
        print(f"User '{u['username']}' created with ID {user_id}.")
    else:
        user_id = keycloak_admin.get_user_id(u["username"])
        print(f"User '{u['username']}' already exists ({user_id}).")

    # Assign roles
    for role in u["roles"]:
        role_rep = keycloak_admin.get_realm_role(role)
        keycloak_admin.assign_realm_roles(user_id, [role_rep])
        print(f"Assigned role '{role}' to user '{u['username']}'.")
