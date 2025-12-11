# initialize_db.py
from app.services.database_manager import DatabaseManager

# Connect to platform.db
db = DatabaseManager("app/database/platform.db")
db.connect()

# Create tables
db.execute_query("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

db.execute_query("""
CREATE TABLE IF NOT EXISTS security_incidents (
    id INTEGER PRIMARY KEY,
    incident_type TEXT,
    severity TEXT,
    status TEXT,
    description TEXT
)
""")

db.execute_query("""
CREATE TABLE IF NOT EXISTS it_tickets (
    id INTEGER PRIMARY KEY,
    title TEXT,
    priority TEXT,
    status TEXT,
    assigned_to TEXT
)
""")

db.execute_query("""
CREATE TABLE IF NOT EXISTS datasets (
    id INTEGER PRIMARY KEY,
    name TEXT,
    size_bytes INTEGER,
    rows INTEGER,
    source TEXT
)
""")

db.close()
print("Database initialized with all tables!")
