from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/account")
def account_page():
    return render_template("account.html")

if __name__ == "__main__":
    app.run(debug=True)
