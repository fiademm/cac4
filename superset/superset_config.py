# superset/superset_config.py

# Use SQLAlchemy connection string matching your audit DB
SQLALCHEMY_DATABASE_URI = "postgresql://superset:superset@postgres:5432/superset_db"

# Secret key for session signing
SECRET_KEY = "eMBhwavfs95ub9JCba7kh/2b2QoIodfSjN0yzoqsrSk2aF+4AM7qHxXi"

# Enable user self-registration if desired
AUTH_USER_REGISTRATION = True
