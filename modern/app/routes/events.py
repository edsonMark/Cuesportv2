from flask import Blueprint, render_template
from app.models import Event
from datetime import datetime

events_bp = Blueprint('events', __name__, url_prefix='/events')

@events_bp.route('/')
def list_events():
    """List all events"""
    events = Event.query.order_by(Event.date.desc()).all()
    return render_template('events/list.html', events=events)

@events_bp.route('/<int:event_id>')
def view_event(event_id):
    """View single event"""
    event = Event.query.get_or_404(event_id)
    return render_template('events/detail.html', event=event)
