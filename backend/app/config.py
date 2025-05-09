import os

PEP_URL = os.getenv("PEP_URL", "http://pep:5050")
TSE_URL = os.getenv("TSE_URL", "http://trustscore:7000")

KEYCLOAK_SERVER = "http://keycloak:8080"
REALM_NAME      = "zt-abe"
CLIENT_ID       = "flask-backend"
CLIENT_SECRET   = "super-secret-backend"

# Superset / Audit DB (reuse existing PostgreSQL instance)
DATABASE_URI = os.getenv(
    "AUDIT_DATABASE_URI",
    "postgresql://superset:superset@postgres:5432/superset_db"
)
