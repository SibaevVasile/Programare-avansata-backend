from flask import Flask
from flask_cors import CORS
from utils.data import data_bp

app = Flask(__name__)
CORS(app)

# Înregistrăm toate rutele din data.py
app.register_blueprint(data_bp, url_prefix="/data")

if __name__ == '__main__':
    app.run(debug=True)
