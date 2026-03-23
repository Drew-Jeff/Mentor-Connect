import mysql.connector

def create_database():
    conn = mysql.connector.connect(
        host='localhost',
        user='your_username',
        password='your_password'
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS mentors_db")
    conn.close()

def create_table():
    conn = mysql.connector.connect(
        host='localhost',
        user='your_username',
        password='your_password',
        database='mentors_db'
    )
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mentors (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255),
        company VARCHAR(255),
        experience INT,
        specialization VARCHAR(255)
    )
    """)
    conn.close()

create_database()
create_table()
