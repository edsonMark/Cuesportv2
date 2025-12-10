from flask import Blueprint, render_template
from app.models import GalleryImage

gallery_bp = Blueprint('gallery', __name__, url_prefix='/gallery')

@gallery_bp.route('/')
def list_gallery():
    """List all gallery images"""
    images = GalleryImage.query.order_by(GalleryImage.created_at.desc()).all()
    return render_template('gallery/list.html', images=images)
