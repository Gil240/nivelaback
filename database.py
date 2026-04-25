import psycopg2
import os
#from config import DB_CONFIG


def get_connection():
    return psycopg2.connect(os.environ.get("DATABASE_URL"))

#    return psycopg2.connect(**DB_CONFIG)