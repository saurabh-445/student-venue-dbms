import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",  # Change locally when testing; do NOT push real password
    "database": "venue_dbms"
}

def get_connection():
    """Creates and returns a MySQL database connection."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            return conn
    except Error as err:
        print(f"Database Connection Error: {err}")
        return None