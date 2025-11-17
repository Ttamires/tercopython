from flask import Flask

app = Flask(__name__)

# Import routes DEPOIS de criar o app
from terco.routes import bp
app.register_blueprint(bp)