import mysql.connector

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="avinash",
        password="avinash",
        database="attendance_system",
        auth_plugin="mysql_native_password"
    )
