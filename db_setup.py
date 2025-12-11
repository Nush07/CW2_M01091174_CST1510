# db_setup.py
from app.services.database_manager import DatabaseManager

# Adjust the path if needed
db = DatabaseManager("database/platform.db")
db.connect()

# Users table
db.execute_query("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

# Security incidents table
db.execute_query("""
CREATE TABLE IF NOT EXISTS security_incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    incident_type TEXT,
    severity TEXT,
    status TEXT,
    description TEXT
)
""")

# Datasets table
db.execute_query("""
CREATE TABLE IF NOT EXISTS datasets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    size_bytes INTEGER,
    rows INTEGER,
    source TEXT
)
""")

# IT tickets table
db.execute_query("""
CREATE TABLE IF NOT EXISTS it_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    priority TEXT,
    status TEXT,
    assigned_to TEXT
)
""")

db.close()
print("All tables created successfully!")

