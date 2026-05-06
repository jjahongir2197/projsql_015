
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from users import user_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blue.db'

db = SQLAlchemy(app)

app.register_blueprint(user_bp, url_prefix='/users')

if __name__ == '__main__':
    app.run(debug=True)
