from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sign-in")
def sign_in():
    return render_template("sign-in.html")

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
            print("registration successful")

    return render_template("/sign-up.html")

def create_database():
    connection = sqlite3.connect("auth.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

if __name__ == "__main__":
    app.run(debug=True)