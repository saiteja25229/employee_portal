import mysql.connector
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="9390996556@Ab",
        database="employee_portal"
    )