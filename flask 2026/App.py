from flask import Flask,render_template , request# pyright: ignore[reportMissingImports]
from flask_sqlalchemy import SQLAlchemy # pyright: ignore[reportMissingImports]

App = Flask(__name__)
App.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///user.db'

db = SQLAlchemy(App) 

class User(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(200), nullable=False)
    password = db.Column(db.String(100), nullable=False)
# Assuming your Flask variable is named 'app'
with App.app_context():
    db.create_all()





@App.route("/")
def home():
  return render_template("index.html")
@App.route("/nav")
def nav():
  return render_template("nav.html")
@App.route("/about")
def about():
  return render_template("about.html")
@App.route("/login", methods = ["GET","POST"])
def login():
    if request.method == "POST":
      username = request.form["username"]
      password = request.form["password"]
      new_user = User(
         username = username,
         password=password
      )
      db.session.add(new_user)
      db.session.commit()
      
      
    return render_template("form.html")

if __name__=='__main__':
  
  App.run(debug=True)