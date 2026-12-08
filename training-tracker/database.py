import pymysql
from getpass import getpass

passord = getpass("Databasepassord: ")

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="Aldino",
        password=passord,
        database="training_tracker",
        port=3306
    )