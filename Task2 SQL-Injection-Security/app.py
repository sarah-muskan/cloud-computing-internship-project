from flask import Flask, request
import sqlite3
from cryptography.fernet import Fernet

app = Flask(__name__)

# Generate encryption key
key = Fernet.generate_key()
cipher = Fernet(key)

# Connect to database
conn = sqlite3.connect('database.db', check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT
)
""")

# Encrypt password
def encrypt_password(password):
    return cipher.encrypt(password.encode())

# Register user
@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]
    password = encrypt_password(request.form["password"])

    cursor.execute(
        "INSERT INTO users(username,password) VALUES (?,?)",
        (username, password)
    )

    conn.commit()

    return "User Registered Successfully"


# Login user
@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )

    user = cursor.fetchone()

    if user:

        stored_password = cipher.decrypt(user[2]).decode()

        if stored_password == password:
            return "Login Successful"

        else:
            return "Invalid Password"

    return "User Not Found"


if __name__ == "__main__":
    app.run(debug=True)