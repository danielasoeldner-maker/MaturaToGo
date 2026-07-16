from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route("/")
def startseite():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/lernmodus")
def lernmodus():
    return render_template("lernmodus.html")

@app.route("/basicmodus")
def basicmodus():
    return render_template("basicmodus.html")

@app.route("/maturamodus")
def maturamodus():
    return render_template("maturamodus.html")