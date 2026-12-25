from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

auth = Blueprint("auth", __name__)
auth.secret_key = os.getenv("SECRET_KEY_MATH_GAME")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "auth.db")

def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

@auth.route("/sign-up", methods=["GET", "POST"])
def sign_up():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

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

                return render_template(
                    "sign-up.html",
                    error="Username already exists"
                )

            finally:
                if connection:
                    connection.close()    
            
            return redirect(url_for("auth.sign_in"))      
            
    return render_template("sign-up.html")

@auth.route("/sign-in", methods=["GET", "POST"])
def sign_in():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        print(username)
        print(password)

        connection = sqlite3.connect(DATABASE)
        connection.row_factory = sqlite3.Row

        user = connection.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        connection.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user[0]
            session["username"] = user[1]
            session["created_at"] = user[3]
            print("sign in is successful")
            return redirect(url_for("auth.account"))

    return render_template("sign-in.html", error="invalid username or password")

@auth.route("/account")
def account():

    if "username" not in session:
        return redirect(url_for("auth.sign_in"))
    
    username = session.get("username")
    user_id = session.get("user_id")
    created_at = session.get("created_at")

    return render_template("account.html", username=username, user_id=user_id, created_at=created_at)

@auth.route("/logout")
def logout():

    session.pop("username", None)

    return redirect(url_for("home"))

@auth.route("/delete_account", methods=["POST"])
def delete_account():

    if "user_id" not in session:
        return redirect(url_for("auth.sign-in"))

    user_id = session["user_id"]

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,)
    )

    conn.commit()
    conn.close()

    session.clear()

    return redirect(url_for("home"))