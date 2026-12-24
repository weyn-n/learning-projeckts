from flask import Flask, render_template
from auth import auth, create_database
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY_MATH_GAME")

app.register_blueprint(auth)

@app.route("/")
def home():
    return render_template("index.html")

create_database()

if __name__ == "__main__":
    app.run(debug=True)