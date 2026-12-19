from flask import Flask, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "auth.db")

def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sign-up", methods=["GET", "POST"])
def sign_up():

    if request.method == "POST":

        username = request.form.get("username").strip()
        password = request.form.get("password").strip()

        print(username)
        print(password)

        if not username or not password:
            print("all fields are required")

        elif len(username) < 4:
            print("usernaem must contain at least 4 characters")

        elif len(password) < 8:
            print("password must contain at least 8 characters")

        else:
            hashed_password = generate_password_hash(password)

            connection = sqlite3.connect(DATABASE)

            try:
                connection.execute(
                    "INSERT INTO users (username, password) VALUES (?, ?)",
                    (username, hashed_password)
                )

                connection.commit()
                print("registration successful")

            except sqlite3.IntegrityError:
                print("username already exists")

            finally:
                connection.close()     
            
            return redirect(url_for("sign_in"))      
            
    return render_template("/sign-up.html")

@app.route("/sign-in", methods=["GET", "POST"])
def sign_in():

    if request.method == "POST":

        username = request.form.get("username").strip()
        password = request.form.get("password").strip()

        print(username)
        print(password)

        connection = sqlite3.connect(DATABASE)
        connection.row_factory = sqlite3.Row

        user = connection.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        connection.close()

        if user is None:
            print("user does not exist")

        elif not check_password_hash(user["password"], password):
            print("password is incorrect")

        else:
            print("Sign in is successful")
            return redirect(url_for("account"))

    return render_template("sign-in.html")

@app.route("/account")
def account():

    return render_template("account.html")


if __name__ == "__main__":
    create_database()
    app.run(debug=True)