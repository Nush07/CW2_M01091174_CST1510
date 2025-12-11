# app/services/user_service.py
import hashlib
from app.data.db import load_users, insert_user

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username: str, password: str, role="user"):
    users = load_users()
    if any(u["username"] == username for u in users):
        return False, "Username already exists."
    hashed = hash_password(password)
    insert_user(username, hashed, role)
    return True, f"User '{username}' registered!"

def authenticate_user(username: str, password: str):
    users = load_users()
    hashed = hash_password(password)
    for user in users:
        if user["username"] == username and user["password"] == hashed:
            return True, "Login successful!"
    return False, "Login failed."

