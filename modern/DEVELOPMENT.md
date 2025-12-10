# CSAN Website Development Guide

Complete guide for developing and customizing the Cue Sports Association of Nigeria website.

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Adding New Features](#adding-new-features)
3. [Working with HTMX](#working-with-htmx)
4. [Customizing Templates](#customizing-templates)
5. [Database Operations](#database-operations)
6. [Deployment Guide](#deployment-guide)

## Architecture Overview

### Technology Stack
- **Backend**: Flask (Python web framework)
- **Database**: SQLAlchemy ORM with SQLite
- **Frontend**: Tailwind CSS (utility-first CSS)
- **Interactivity**: HTMX (modern web interactions)
- **Template Engine**: Jinja2

### Key Design Principles
1. **Server-Driven**: All logic on backend, HTMX swaps fragments
2. **Modular**: Reusable components and templates
3. **Progressive Enhancement**: Works without JavaScript
4. **Mobile-First**: Responsive design from the start

## Adding New Features

### 1. Add a New Database Model

**File**: `app/models.py`

```python
from app import db
from datetime import datetime

class Tournament(db.Model):
    __tablename__ = 'tournaments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    max_participants = db.Column(db.Integer, default=32)
    current_participants = db.Column(db.Integer, default=0)
    status = db.Column(db.String(50), default='pending')  # pending, ongoing, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Tournament {self.name}>'
```

Then initialize the table:
```python
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
```

### 2. Create a New Blueprint (Route)

**File**: `app/routes/tournaments.py`

```python
from flask import Blueprint, render_template, request
from app.models import Tournament
from datetime import datetime

tournaments_bp = Blueprint('tournaments', __name__, url_prefix='/tournaments')

@tournaments_bp.route('/')
def list_tournaments():
    """List all tournaments"""
    tournaments = Tournament.query.filter(
        Tournament.status != 'completed'
    ).order_by(Tournament.start_date).all()
    return render_template('tournaments/list.html', tournaments=tournaments)

@tournaments_bp.route('/<int:tournament_id>')
def view_tournament(tournament_id):
    """View tournament details"""
    tournament = Tournament.query.get_or_404(tournament_id)
    return render_template('tournaments/detail.html', tournament=tournament)

@tournaments_bp.route('/<int:tournament_id>/join', methods=['POST'])
def join_tournament(tournament_id):
    """Join a tournament (HTMX endpoint)"""
    tournament = Tournament.query.get_or_404(tournament_id)
    
    # Validation
    if tournament.current_participants >= tournament.max_participants:
        return render_template('fragments/tournament_full.html'), 400
    
    if tournament.status != 'pending':
        return render_template('fragments/tournament_closed.html'), 400
    
    # Add logic to register participant
    tournament.current_participants += 1
    db.session.commit()
    
    return render_template('fragments/tournament_joined.html', tournament=tournament), 201
```

### 3. Register the Blueprint

**File**: `app/__init__.py`

```python
def create_app():
    # ... existing code ...
    
    from app.routes.tournaments import tournaments_bp
    app.register_blueprint(tournaments_bp)
    
    return app
```

### 4. Create Templates

**File**: `app/templates/tournaments/list.html`

```html
{% extends 'base.html' %}

{% block title %}Tournaments - CSAN{% endblock %}

{% block content %}
<section class="bg-gradient-to-r from-red-600 to-red-700 text-white py-16">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 class="text-4xl font-bold mb-4">Tournaments</h1>
    </div>
</section>

<section class="py-16 bg-gray-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {% if tournaments %}
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {% for tournament in tournaments %}
            <div class="bg-white rounded-lg shadow-md hover:shadow-lg transition">
                <div class="p-6">
                    <h3 class="text-xl font-bold text-gray-900 mb-2">
                        {{ tournament.name }}
                    </h3>
                    <p class="text-gray-600 text-sm mb-4">
                        {{ tournament.description[:100] }}...
                    </p>
                    <div class="mb-4 space-y-2">
                        <p class="text-sm">
                            <span class="text-gray-600">Participants:</span>
                            <span class="font-bold">{{ tournament.current_participants }}/{{ tournament.max_participants }}</span>
                        </p>
                        <p class="text-sm">
                            <span class="text-gray-600">Status:</span>
                            <span class="font-bold text-red-600">{{ tournament.status | title }}</span>
                        </p>
                    </div>
                    <a href="/tournaments/{{ tournament.id }}" class="text-red-600 font-semibold hover:text-red-700">
                        View Details →
                    </a>
                </div>
            </div>
            {% endfor %}
        </div>
        {% endif %}
    </div>
</section>
{% endblock %}
```

**File**: `app/templates/tournaments/detail.html`

```html
{% extends 'base.html' %}

{% block title %}{{ tournament.name }} - CSAN{% endblock %}

{% block content %}
<section class="bg-gradient-to-r from-red-600 to-red-700 text-white py-16">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <a href="/tournaments" class="text-red-100 hover:text-white">← Back</a>
    </div>
</section>

<section class="py-16 bg-white">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 class="text-4xl font-bold text-gray-900 mb-6">{{ tournament.name }}</h1>
        
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
            <div>
                <p class="text-gray-600 mb-2">Description</p>
                <p class="text-gray-800">{{ tournament.description }}</p>
            </div>
            <div class="space-y-4">
                <div>
                    <p class="text-gray-600 text-sm">Location</p>
                    <p class="font-bold text-gray-900">{{ tournament.location }}</p>
                </div>
                <div>
                    <p class="text-gray-600 text-sm">Dates</p>
                    <p class="font-bold text-gray-900">
                        {{ tournament.start_date.strftime('%B %d') }} - 
                        {{ tournament.end_date.strftime('%B %d, %Y') }}
                    </p>
                </div>
                <div>
                    <p class="text-gray-600 text-sm">Participants</p>
                    <p class="font-bold text-gray-900">
                        {{ tournament.current_participants }}/{{ tournament.max_participants }}
                    </p>
                </div>
            </div>
        </div>
        
        {% if tournament.status == 'pending' %}
        <button 
            hx-post="/tournaments/{{ tournament.id }}/join"
            hx-target="#join-section"
            hx-swap="outerHTML"
            class="bg-red-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-red-700 transition"
            id="join-section">
            Join Tournament
        </button>
        {% endif %}
    </div>
</section>
{% endblock %}
```

## Working with HTMX

### Core HTMX Attributes

```html
<!-- POST form with HTMX -->
<form hx-post="/api/register" 
      hx-target="#form-response"
      hx-swap="outerHTML"
      hx-indicator="#spinner">
    <!-- form fields -->
    <button type="submit">Submit</button>
</form>

<!-- Registration Form Example -->
<form hx-post="/api/register" hx-target="#form-result" hx-swap="innerHTML">
  <input name="full_name" required class="input" placeholder="Full Name">
  <input name="email" type="email" required class="input" placeholder="Email">
  <button class="btn-primary">Submit</button>
</form>

<div id="form-result"></div>

<!-- GET request to load content -->
<div hx-get="/api/news?limit=5"
     hx-trigger="load"
     hx-target="#news-container">
    Loading...
</div>

<!-- Swap variations -->
<!-- outerHTML: Replace entire element -->
<div hx-post="/submit" hx-swap="outerHTML"></div>

<!-- innerHTML: Replace inner content -->
<div hx-post="/submit" hx-swap="innerHTML"></div>

<!-- beforebegin/afterbegin/beforeend/afterend -->
<div hx-post="/submit" hx-swap="afterend"></div>

<!-- With delay -->
<div hx-get="/data" hx-swap="innerHTML swap:1s"></div>

<!-- With transitions -->
<div hx-get="/data" hx-swap="innerHTML transition:true"></div>

<!-- Multiple targets -->
<button hx-post="/submit" 
        hx-target="#primary, #secondary">
    Submit
</button>

<!-- Event Loading Example -->
<button hx-get="/api/events" hx-target="#event-list" hx-swap="innerHTML">
  Load Upcoming Tournaments
</button>
<div id="event-list"></div>
```

### Server Response Examples

**Success Response (201):**
```python
@app.route('/register', methods=['POST'])
def register():
    # Process registration...
    member = Member(...)
    db.session.add(member)
    db.session.commit()
    
    return render_template('fragments/registration_success.html', member=member), 201
```

**Error Response (422):**
```python
@app.route('/register', methods=['POST'])
def register():
    errors = validate_form(request.form)
    
    if errors:
        return render_template('fragments/registration_errors.html', errors=errors), 422
```

**Redirect Response:**
```python
return render_template('fragments/redirect.html', url='/events'), 200
# With HX-Redirect header
response = make_response('', 200)
response.headers['HX-Redirect'] = '/events'
return response
```

### HTMX Event Listeners

```html
<script>
// After successful request
document.addEventListener('htmx:afterRequest', function(event) {
    if (event.detail.xhr.status >= 200 && event.detail.xhr.status < 300) {
        console.log('Success!');
    }
});

// On swap
document.addEventListener('htmx:afterSwap', function(event) {
    console.log('Element swapped:', event.detail.xhr.responseText);
});

// On error
document.addEventListener('htmx:responseError', function(event) {
    console.error('Error:', event.detail.xhr.status);
});
</script>
```

## Customizing Templates

### Component System

Create reusable components for consistency:

**File**: `app/templates/components/button.html`

```html
<!-- Reusable button component -->
<a href="{{ url }}" 
   class="inline-block px-6 py-2 rounded-lg font-semibold transition {{ 
       'bg-red-600 text-white hover:bg-red-700' if primary else 'bg-gray-200 text-gray-900 hover:bg-gray-300' 
   }}">
    {{ text }}
</a>
```

Usage:
```html
{% include 'components/button.html' with url='/events', text='View Events', primary=true %}
```

### Creating Card Components

**File**: `app/templates/components/card.html`

```html
<div class="bg-white rounded-lg shadow-md hover:shadow-lg transition p-6">
    {% if image_url %}
    <img src="{{ image_url }}" alt="{{ title }}" class="w-full h-48 object-cover rounded-lg mb-4">
    {% endif %}
    
    <h3 class="text-xl font-bold text-gray-900 mb-3">{{ title }}</h3>
    <p class="text-gray-600 mb-4">{{ description }}</p>
    
    {% if action_url %}
    <a href="{{ action_url }}" class="text-red-600 font-semibold hover:text-red-700">
        {{ action_text | default('Read More') }} →
    </a>
    {% endif %}
</div>
```

### Template Inheritance Chain

```
base.html (layout, nav, footer)
  └─ page.html (page-specific layout)
      └─ content.html (actual page content)
```

## Database Operations

### Using the Flask Shell

```bash
python run.py shell
```

```python
# Create
from app.models import Event
event = Event(title="Test", location="Lagos", date=datetime.now())
db.session.add(event)
db.session.commit()

# Read
events = Event.query.all()
event = Event.query.filter_by(location="Lagos").first()
event = Event.query.get(1)

# Update
event.title = "Updated Title"
db.session.commit()

# Delete
db.session.delete(event)
db.session.commit()

# Query with filtering
events = Event.query.filter(Event.date > datetime.now()).all()
events = Event.query.order_by(Event.date.desc()).limit(5).all()
```

### Database Migrations

For schema changes, use Alembic:

```bash
pip install Flask-Migrate
```

Update `app/__init__.py`:
```python
from flask_migrate import Migrate
migrate = Migrate()
migrate.init_app(app, db)
```

Create migrations:
```bash
flask db init
flask db migrate -m "Add tournament model"
flask db upgrade
```

## Deployment Guide

### Heroku Deployment

1. **Install Heroku CLI:**
```bash
brew tap heroku/brew && brew install heroku
```

2. **Create Procfile:**
```
web: python run.py
release: python seed.py
```

3. **Deploy:**
```bash
heroku create your-app-name
heroku addons:create heroku-postgresql:hobby-dev
heroku config:set SECRET_KEY="your-secret-key"
git push heroku main
```

### Railway Deployment

1. Connect GitHub repository to Railway
2. Add environment variables in project settings
3. Railway auto-deploys on push

### Render Deployment

1. Connect GitHub repository
2. Select Python as runtime
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python run.py`

### Environment Variables for Production

```
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=<your-super-secret-key>
DATABASE_URL=postgresql://user:password@host/dbname
```

### Performance Optimization

1. **Enable Caching:**
```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/events')
@cache.cached(timeout=300)
def list_events():
    return render_template('events/list.html', events=Event.query.all())
```

2. **Database Indexing:**
```python
class Event(db.Model):
    __tablename__ = 'events'
    id = db.Column(db.Integer, primary_key=True, index=True)
    date = db.Column(db.DateTime, nullable=False, index=True)
    location = db.Column(db.String(200), nullable=False, index=True)
```

3. **Pagination:**
```python
@app.route('/news')
def list_news():
    page = request.args.get('page', 1, type=int)
    articles = News.query.order_by(News.created_at.desc()).paginate(page=page, per_page=12)
    return render_template('news/list.html', articles=articles)
```

## Best Practices

### Code Organization
- Keep templates in `templates/` organized by feature
- Group related routes in separate blueprint files
- Use components for repeated HTML patterns
- Keep database models in `models.py`

### Template Best Practices
- Use template inheritance (extends/blocks)
- Create components for reusability
- Use Jinja2 filters for formatting
- Keep business logic in Python, presentation in templates

### HTMX Best Practices
- Always validate on server
- Return proper HTTP status codes
- Use fragments for responses
- Provide loading indicators
- Handle errors gracefully

### Database Best Practices
- Always validate input
- Use indexes on frequently queried fields
- Keep transactions short
- Use foreign keys for relationships
- Regular backups

---

For more help, check the main README.md or contact poolnigeria@gmail.com
