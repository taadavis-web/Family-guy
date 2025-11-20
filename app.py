from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

app.secret_key = 'top-secret'



@app.route ("/")
def home ():
    return render_template ("index.html")



@app.route ("/character",methods=['GET','POST'])
def character ():
    charactername=''
    characterrating=''
    if request.method=='POST':
        charactername=request.form.get('name')
        characterrating=request.form.get('rating')
    return render_template ("character.html", charactername=charactername,characterrating=characterrating)

