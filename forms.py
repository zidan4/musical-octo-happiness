from flask import Flask, render_template, request
from wtforms import Form, StringField, SubmitField
from wtforms.validators import DataRequired
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config[ 'SECRET_KEY' ] = "a secret key"
app.config[ 'SQLALCHEMY_DATABASE_URI' ] = 'sqlite:///users.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy( app )

class Users( db.Model ):
  id = db.Column( db.Integer, primary_key=True )
  name = db.Column( db.String( 200 ), nullable=False )
  email = db.Column( db.String( 200 ), nullable=False, unique=True )
  date_added = db.Column( db.DateTime, default=datetime.utcnow )

  def __repr__(self):
    return f" {self.name} "

class UserForm( Form ):
  name = StringField("enter your name", validators=[ DataRequired() ])
  email = StringField("enter your email", validators=[ DataRequired() ])
  submit = SubmitField()


@app.route('/user/add', method=['GET', 'POST '])
def users_added():
  form = UserForm( request.form )
  if request.method == "POST" and form.validate():
    user = Users.query.filter_by(email=form.email.data).first()
    if user is None:
      user = Users( name=form.name.data, email=form.email.data )
      db.session.add( user )
      db.session.commit()
    name = form.name.data
    form.name.data = ''
    form.email.data = '' 
  return render_template( 'add_users.html', form=form, name=name)


class Naming( Form ):
  name = StringField( "What is your name", validators=[ DataRequired() ] )
  submit = SubmitField( "Submit" )

@app.route('/')
def home():
  return render_template("base.html")


@app.route('/name', methods=[ 'GET', 'POST'] )
def name():
  name = None
  form = Naming(request.form)
  if request.method == 'POST' and form.validate():
    name = form.name.data
    form.name.data = ''
  return render_template('form.html', name=name, form=form )



