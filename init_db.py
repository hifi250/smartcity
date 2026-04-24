import sqlite3
import os

# Define the database name
db_name = "smart_city.db"

def create_database():
    # Connect (this creates the file if it doesn't exist)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # 1. Create Sensors Table (for Temperature, Water Level, etc.)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            value TEXT NOT NULL,
            unit TEXT
        )
    ''')

    # 2. Create Projects Table (Smart City scenarios)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT,
            status TEXT
        )
    ''')

    # Add initial data to match your dashboard
    cursor.executemany("INSERT INTO sensors (type, value, unit) VALUES (?, ?, ?)", [
        ('Temperature', '28', '°C'),
        ('Water Level', '76', '%'),
        ('Connected Devices', '24', None),
        ('AI Status', 'Online', None)
    ])

    cursor.executemany("INSERT INTO projects (title, category, status) VALUES (?, ?, ?)", [
        ('Smart Traffic System', 'IoT', 'Active'),
        ('Automated Irrigation', 'Agriculture', 'Completed'),
        ('Secure Network Grid', 'Security', 'In Progress')
    ])

    conn.commit()
    conn.close()
    print(f"Success! '{db_name}' has been created in {os.getcwd()}")

if __name__ == "__main__":
    create_database()