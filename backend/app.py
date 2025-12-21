from flask import Flask
from flask_cors import CORS
from flask_mail import Mail
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "*"}})

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

# Flask-Mail configuration
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS', 'True') == 'True'
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

# Initialize Flask-Mail
mail = Mail(app)

from databases.database import init_db
init_db()

from routes.auth_routes import auth_bp
from routes.chat_routes import chat_bp
from routes.contact_routes import contact_bp, init_mail
from routes.kaustav_routes import kaustav_bp

# Initialize mail in contact routes
init_mail(mail)

app.register_blueprint(auth_bp)
app.register_blueprint(chat_bp)
app.register_blueprint(contact_bp)
app.register_blueprint(kaustav_bp)

if __name__ == '__main__':
    app.run(debug=True)