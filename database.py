import sqlite3

def create_database():
    connection = sqlite3.connect("internships.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS internships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT,
            role TEXT,
            deadline TEXT,
            status TEXT
        )
    """)

    connection.commit()
    connection.close()

create_database()