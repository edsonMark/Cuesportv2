from flask import Blueprint, render_template, request
from app import db
from app.models import ContactMessage

contact_bp = Blueprint('contact', __name__, url_prefix='/contact')

@contact_bp.route('/', methods=['GET'])
def contact_page():
    """Show contact form"""
    return render_template('contact/form.html')

@contact_bp.route('/', methods=['POST'])
def submit_contact():
    """Process contact form (HTMX endpoint)"""
    data = request.form
    
    # Validation
    errors = {}
    if not data.get('name'):
        errors['name'] = 'Name is required'
    if not data.get('email'):
        errors['email'] = 'Email is required'
    if not data.get('subject'):
        errors['subject'] = 'Subject is required'
    if not data.get('message'):
        errors['message'] = 'Message is required'
    
    if errors:
        return render_template('fragments/contact_errors.html', errors=errors), 422
    
    # Save message
    message = ContactMessage(
        name=data.get('name'),
        email=data.get('email'),
        subject=data.get('subject'),
        message=data.get('message')
    )
    
    db.session.add(message)
    db.session.commit()
    
    return render_template('fragments/contact_success.html'), 201
