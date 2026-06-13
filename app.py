from flask import Flask, render_template, request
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
        return "Registration Successful"
    else:
        return "email already exists"

app.run(debug=True)