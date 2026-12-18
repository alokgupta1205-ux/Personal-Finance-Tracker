import os
import mysql.connector
from mysql.connector import Error

from . import config as config_

config_.load_env()


def get_db_config():
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_DATABASE"),
        "autocommit": True,
    }

def create_connection():
    config = get_db_config()

    missing_fields = []
    for key in ["user", "password", "database"]:
        if not config.get(key):
            missing_fields.append(key)

    if missing_fields:
        raise ValueError(
            "Missing database configuration for: "
            + ", ".join(missing_fields)
            + ". Check your local.env file."
        )

    try:
        connection = mysql.connector.connect(**config)
        return connection
    except Error as exc:
        raise RuntimeError(f"MySQL connection failed: {exc}") from exc


def test_connection():
    connection = create_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        result = cursor.fetchone()
        print(f"Connected successfully to database: {result[0]}")
    finally:
        cursor.close()
        connection.close()