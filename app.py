from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

app.secret_key = 'top-secret'



@app.route ("/")
def home ():
    return render_template ("index.html")



@app.route ("/character")
def character ():
    return render_template ("character.html")

