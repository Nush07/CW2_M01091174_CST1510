# app/data/db.py
import os

USERS_FILE = os.path.join(os.path.dirname(__file__), "users.txt")

def load_users():
    """Load users from users.txt"""
    if not os.path.exists(USERS_FILE):
        return []
    users = []
    with open(USERS_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:  # username,password,role
                username, password, role = parts
                users.append({"username": username, "password": password, "role": role})
    return users

def insert_user(username, password, role="user"):
    """Add user to users.txt"""
    with open(USERS_FILE, "a") as f:
        f.write(f"{username},{password},{role}\n")
