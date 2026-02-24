import sqlite3
import os

# 1. HARDCODED SECRET (CWE-798)
# CodeQL should flag this as a security risk.
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"

def get_user_data(username):
    # 2. SQL INJECTION (CWE-89)
    # Using f-strings to build queries is unsafe. 
    # CodeQL tracks "tainted" input from the username variable to the execution point.
    db = sqlite3.connect("users.db")
    cursor = db.cursor()
    
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()

def run_system_command(cmd):
    # 3. OS COMMAND INJECTION (CWE-78)
    # Passing unsanitized input to os.system.
    os.system(cmd)

if __name__ == "__main__":
    user_input = input("Enter username: ")
    print(get_user_data(user_input))
