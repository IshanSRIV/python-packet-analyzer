from flask import Flask, request
import sqlite3
import bcrypt

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = "SELECT password FROM users WHERE username=?"
    cursor.execute(query, (username,))

    result = cursor.fetchone()

    if result and bcrypt.checkpw(password.encode(), result[0]):
        return "Login Successful"
    else:
        return "Invalid Credentials"