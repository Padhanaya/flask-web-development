from flask import Flask, render_template, request, redirect
from db import Database

app = Flask(__name__)

dbo = Database()

@app.route('/')
def hello_world():
    return render_template('login.html')  



@app.route('/register')
def register():
    return render_template('register.html')

@app.route("/perform_registration", methods = ['POST'])
def perform_registration():
    name = request.form.get("user's name")
    email = request.form.get("user's email")
    password = request.form.get("user's password")
    result = dbo.insert(name, email, password)
    if result:
        return render_template("login.html", message = "Registration successful. Kindly login to proceed")
    else:
        return render_template("register.html", message ="Email already exist" )
    
    
@app.route("/perform_login", methods = ["post"])
def perform_login():
    email = request.form.get("user's email")
    password = request.form.get("user's password")
    
    response = dbo.search(email, password)
    if response:
        return redirect("/profile")
    else:
        return render_template("login.html", message = 'incorrect login password/email')
    
@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/NER")
def ner():
    return render_template("ner.html")

@app.route("/perform_ner", method = ["post"])
def perform_ner():
    text = request.form.get("ner_text")

app.run(debug=True)