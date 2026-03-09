import sqlite3
import hashlib

# connect database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS records(
id INTEGER PRIMARY KEY AUTOINCREMENT,
data TEXT,
hash TEXT UNIQUE
)
""")

# generate hash
def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

# insert data
def insert_data(data):

    data_hash = generate_hash(data)

    cursor.execute("SELECT * FROM records WHERE hash=?", (data_hash,))
    result = cursor.fetchone()

    if result:
        print("Duplicate data detected. Entry rejected.")

    else:
        cursor.execute(
        "INSERT INTO records(data,hash) VALUES (?,?)",
        (data,data_hash)
        )

        conn.commit()

        print("Data stored successfully.")

# input loop
while True:

    user_input = input("Enter data (type exit to stop): ")

    if user_input.lower() == "exit":
        break

    insert_data(user_input)

conn.close()
