import psycopg2
import os

def get_connection():
    return psycopg2.connect(os.environ.get("postgresql://admin:cibOVB1HTk0K4tybq06m82WZhokSYRQH@dpg-d7lvsi1kh4rs738l9h9g-a.oregon-postgres.render.com/diabetes_db_dov0"))