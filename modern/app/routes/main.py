from flask import Blueprint, render_template
from app.models import News, Event
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Homepage"""
    latest_news = News.query.order_by(News.created_at.desc()).limit(3).all()
    upcoming_events = Event.query.filter(Event.date >= datetime.utcnow()).order_by(Event.date).limit(3).all()
    
    return render_template('index.html', news=latest_news, events=upcoming_events)

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@main_bp.route('/mission')
def mission():
    """Mission page"""
    return render_template('mission.html')

@main_bp.route('/vision')
def vision():
    """Vision page"""
    return render_template('vision.html')
