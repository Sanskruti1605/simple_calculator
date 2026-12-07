import sqlite3
import hashlib
import subprocess

SECRET_KEY = "simple_calc_secret_2024"

def get_user(username):
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(query).fetchone()

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def run_command(user_input):
    result = subprocess.run("echo " + user_input, shell=True, capture_output=True)
    return result.stdout
