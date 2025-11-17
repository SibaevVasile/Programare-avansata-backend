import psycopg2
import psycopg2.extras

def get_db_connection():
    return psycopg2.connect(
        dbname="neondb",
        user="neondb_owner",
        password="npg_UGJA8DrqL1zs",
        host="ep-winter-fog-adc5t2f4-pooler.c-2.us-east-1.aws.neon.tech",
        sslmode="require"
    )
