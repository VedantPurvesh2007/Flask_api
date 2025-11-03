import mysql.connector

def connect_to_database():
    """Connect to MySQL with trimurti_studio_art database"""
    return mysql.connector.connect(
        host="localhost",
        user="SWAMI",
        password="1878",
        database="trimurti_studio_art"
    )