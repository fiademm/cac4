FROM apache/superset:latest

RUN pip install psycopg2-binary
COPY superset_config.py /app/pythonpath/superset_config.py
COPY init/create_access_log_table.sql /docker-entrypoint-initdb.d/
