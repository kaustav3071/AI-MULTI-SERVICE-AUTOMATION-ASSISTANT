from flask import Blueprint, request, jsonify
from flask_mail import Mail, Message
import os

contact_bp = Blueprint('contact', __name__)

mail = None

def init_mail(app_mail):
    global mail
    mail = app_mail


@contact_bp.route('/contact', methods=['POST'])
def send_contact_email():
    try:
        data = request.json
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message_text = data.get('message', '').strip()
        
        if not name or not email or not message_text:
            return jsonify({'error': 'All fields are required'}), 400
        
        if '@' not in email:
            return jsonify({'error': 'Invalid email address'}), 400
        
        msg = Message(
            subject=f'Contact Form Submission from {name}',
            sender=os.getenv('MAIL_USERNAME'),
            recipients=[os.getenv('ADMIN_EMAIL')],
            body=f"""
New contact form submission:

Name: {name}
Email: {email}

Message:
{message_text}
            """
        )
        
        mail.send(msg)
        
        return jsonify({
            'success': True,
            'message': 'Your message has been sent successfully!'
        })
        
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return jsonify({
            'error': 'Failed to send message. Please try again later.',
            'details': str(e)
        }), 500
