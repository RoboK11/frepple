import os
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

conn = psycopg2.connect(
    host=os.environ.get('POSTGRES_HOST', 'localhost'),
    port=os.environ.get('POSTGRES_PORT', '5432'),
    user=os.environ.get('POSTGRES_USER', 'postgres'),
    password=os.environ.get('POSTGRES_PASSWORD', 'postgres'),
    dbname=os.environ.get('POSTGRES_DBNAME', 'postgres')
)
conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
cur = conn.cursor()

for db_name in ['frepple0', 'frepple1', 'frepple2']:
    cur.execute(f"SELECT 1 FROM pg_database WHERE datname='{db_name}'")
    if not cur.fetchone():
        cur.execute(f'CREATE DATABASE {db_name}')
        print(f'Database {db_name} created')
    else:
        print(f'Database {db_name} already exists')

conn.close()
