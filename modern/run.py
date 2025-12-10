#!/usr/bin/env python
import os
from app import create_app, db
from app.models import Member, Event, News, GalleryImage, ContactMessage

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'Member': Member,
        'Event': Event,
        'News': News,
        'GalleryImage': GalleryImage,
        'ContactMessage': ContactMessage
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
