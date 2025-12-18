from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///F:/sm/mst/Flask/02_Styling_&_Templates/instance/main.db'
app.config['SECRET_KEY']='a293d7f9993b00499a5a0533'
db=SQLAlchemy(app)
bcrypt=Bcrypt(app)
login_manager=LoginManager(app)
login_manager.login_view= "login_page"
login_manager.login_message="info"

from market import routes
