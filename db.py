import psycopg2

def get_db_connection():
    conn = psycopg2.connect(
        dbname="kids_app",
        user="postgres",
        password="yourpassword",  # replace with your actual password
        host="localhost",
        port="5432"
    )
    return conn
