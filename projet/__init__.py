from flsk import Flask
from .app import app
from modele import *

db.init_app(app)

