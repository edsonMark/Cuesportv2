from flask import Blueprint, render_template, request, jsonify
from app import db
from app.models import Member

members_bp = Blueprint('members', __name__, url_prefix='/register')

@members_bp.route('/', methods=['GET'])
def registration_page():
    """Show registration form"""
    return render_template('members/register.html')

@members_bp.route('/', methods=['POST'])
def register_member():
    """Process member registration (HTMX endpoint)"""
    from flask import render_template_string
    
    data = request.form
    
    # Validation
    errors = {}
    if not data.get('first_name'):
        errors['first_name'] = 'First name is required'
    if not data.get('last_name'):
        errors['last_name'] = 'Last name is required'
    if not data.get('email'):
        errors['email'] = 'Email is required'
    elif Member.query.filter_by(email=data.get('email')).first():
        errors['email'] = 'Email already registered'
    if not data.get('phone'):
        errors['phone'] = 'Phone is required'
    if not data.get('skill_level'):
        errors['skill_level'] = 'Skill level is required'
    if not data.get('state'):
        errors['state'] = 'State is required'
    
    if errors:
        return render_template('fragments/registration_errors.html', errors=errors), 422
    
    # Create member
    member = Member(
        first_name=data.get('first_name'),
        last_name=data.get('last_name'),
        email=data.get('email'),
        phone=data.get('phone'),
        skill_level=data.get('skill_level'),
        state=data.get('state')
    )
    
    db.session.add(member)
    db.session.commit()
    
    return render_template('fragments/registration_success.html', member=member), 201
