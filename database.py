import psycopg2
from datetime import date

# DATABASE CONNECTION

def connect_db():
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="restaurant_db",
            user="postgres",
            password="rohit11",
            port="5432"
        )
        return conn

    except Exception as e:
        print("Database connection error:", e)
        return None
