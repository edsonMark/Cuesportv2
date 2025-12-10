from flask import Blueprint, render_template
from app.models import News

news_bp = Blueprint('news', __name__, url_prefix='/news')

@news_bp.route('/')
def list_news():
    """List all news articles"""
    page = 1
    articles = News.query.order_by(News.created_at.desc()).paginate(page=page, per_page=12)
    return render_template('news/list.html', articles=articles)

@news_bp.route('/<int:news_id>')
def view_news(news_id):
    """View single news article"""
    article = News.query.get_or_404(news_id)
    related = News.query.filter(News.id != news_id).order_by(News.created_at.desc()).limit(3).all()
    return render_template('news/detail.html', article=article, related=related)
