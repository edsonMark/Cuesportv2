from flask import Blueprint, render_template, request
from app.models import Event, News

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/events', methods=['GET'])
def get_events_fragment():
    """Return events as HTMX fragment"""
    limit = request.args.get('limit', 3, type=int)
    events = Event.query.order_by(Event.date.desc()).limit(limit).all()
    return render_template('fragments/event_list.html', events=events)

@api_bp.route('/news', methods=['GET'])
def get_news_fragment():
    """Return news as HTMX fragment"""
    limit = request.args.get('limit', 3, type=int)
    news = News.query.order_by(News.created_at.desc()).limit(limit).all()
    return render_template('fragments/news_list.html', news=news)
