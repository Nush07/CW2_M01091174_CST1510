import bcrypt
import os
import re

# File to save users
USER_FILE = "users.txt"

# -------------------------------
# Password Functions
# -------------------------------
def hash_password(password):
    """Convert password into a secure hash"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed):
    """Check if password matches the hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

# -------------------------------
# User Functions
# -------------------------------
def user_exists(username):
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, "r") as f:
        for line in f:
            if line.strip().split(",")[0] == username:
                return True
    return False

def register_user(username, password):
    if user_exists(username):
        print(f"Oops! Username '{username}' already taken.")
        return False

    hashed = hash_password(password)
    with open(USER_FILE, "a") as f:
        f.write(f"{username},{hashed}\n")
    print(f"Awesome! '{username}' is now registered.")
    return True

def login_user(username, password):
    if not os.path.exists(USER_FILE):
        print("No users yet, please register first!")
        return False

    with open(USER_FILE, "r") as f:
        for line in f:
            stored_username, stored_hash = line.strip().split(",")
            if stored_username == username:
                if check_password(password, stored_hash):
                    print(f"Welcome back, {username}!")
                    return True
                else:
                    print("Password is wrong, try again.")
                    return False
    print(f"Username '{username}' not found.")
    return False

# -------------------------------
# Simple Validation
# -------------------------------
def validate_username(username):
    if not username.isalnum() or not (3 <= len(username) <= 20):
        return False, "Username should be 3-20 letters/numbers only."
    return True, ""

def validate_password(password):
    if not (6 <= len(password) <= 50):
        return False, "Password should be 6-50 characters."
    return True, ""

def password_strength(password):
    score = 0
    if len(password) >= 8: score += 1
    if re.search(r'[A-Z]', password): score += 1
    if re.search(r'[a-z]', password): score += 1
    if re.search(r'[0-9]', password): score += 1
    if re.search(r'[\W_]', password): score += 1

    if score <= 2:
        return "Weak, choose stronger one!"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong!"

# -------------------------------
# Menu
# -------------------------------
def show_menu():
    print("\n===== Welcome to Cyber Auth System =====")
    print("[1] Register")
    print("[2] Login")
    print("[3] Exit")

def main():
    while True:
        show_menu()
        choice = input("Pick 1-3: ").strip()
        
        if choice == '1':
            print("\n--- Register ---")
            username = input("Username: ").strip()
            valid, msg = validate_username(username)
            if not valid: 
                print(msg)
                continue

            password = input("Password: ").strip()
            valid, msg = validate_password(password)
            if not valid:
                print(msg)
                continue

            print("Password Strength:", password_strength(password))
            if password_strength(password) == "Weak, choose stronger one!":
                continue

            confirm = input("Confirm password: ").strip()
            if confirm != password:
                print("Passwords don't match, try again.")
                continue

            register_user(username, password)

        elif choice == '2':
            print("\n--- Login ---")
            username = input("Username: ").strip()
            password = input("Password: ").strip()
            login_user(username, password)
            input("Press Enter to continue...")

        elif choice == '3':
            print("Bye! Exiting...")
            break

        else:
            print("Invalid choice, pick 1-3.")

if __name__ == "__main__":
    main()
