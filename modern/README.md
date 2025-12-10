# Cue Sports Association of Nigeria (CSAN) - Modern Website

A modern, fully-featured website for the Cue Sports Association of Nigeria built with **Flask**, **HTMX**, and **Tailwind CSS**. This is a production-ready rebuild of cuesports.com.ng with dynamic features, improved UX, and complete HTMX interactivity.

## 🎯 Features

### Core Features
- ✅ **Responsive Design** - Mobile-first, fully responsive UI with Tailwind CSS
- ✅ **HTMX Integration** - Dynamic interactions without heavy JavaScript frameworks
- ✅ **Member Registration** - Sign up form with validation
- ✅ **Event Management** - Display and manage tournaments and competitions
- ✅ **News & Articles** - Blog-style news section with pagination
- ✅ **Photo Gallery** - Image gallery with hover effects
- ✅ **Contact Form** - Easy way for visitors to reach out
- ✅ **Admin-Ready** - Database-backed, easily extensible

### Technical Highlights
- **Backend**: Flask with SQLAlchemy ORM
- **Frontend**: Tailwind CSS + HTMX (no heavy JS frameworks)
- **Database**: SQLite (easily swappable with PostgreSQL)
- **Forms**: Server-side validation with HTMX fragments
- **Architecture**: Modular templates, reusable components

## 📋 Project Structure

```
modern/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # Database models
│   ├── routes/                  # Route blueprints
│   │   ├── main.py              # Homepage routes
│   │   ├── events.py            # Events routes
│   │   ├── news.py              # News routes
│   │   ├── gallery.py           # Gallery routes
│   │   ├── members.py           # Member registration
│   │   ├── contact.py           # Contact form
│   │   └── api.py               # API fragments
│   ├── templates/               # Jinja2 templates
│   │   ├── base.html            # Base layout
│   │   ├── index.html           # Homepage
│   │   ├── about.html           # About page
│   │   ├── mission.html         # Mission page
│   │   ├── vision.html          # Vision page
│   │   ├── components/          # Reusable components
│   │   │   ├── navbar.html
│   │   │   ├── footer.html
│   │   │   ├── hero.html
│   │   │   ├── event_card.html
│   │   │   └── news_card.html
│   │   ├── fragments/           # HTMX fragments
│   │   │   ├── registration_success.html
│   │   │   ├── registration_errors.html
│   │   │   ├── contact_success.html
│   │   │   └── contact_errors.html
│   │   ├── events/
│   │   │   ├── list.html
│   │   │   └── detail.html
│   │   ├── news/
│   │   │   ├── list.html
│   │   │   └── detail.html
│   │   ├── gallery/
│   │   │   └── list.html
│   │   ├── members/
│   │   │   └── register.html
│   │   └── contact/
│   │       └── form.html
│   └── static/                  # Static files
│       ├── css/
│       ├── js/
│       └── images/
├── run.py                       # Application entry point
├── seed.py                      # Database seed script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone/Create the project directory:**
```bash
cd /Users/Edson.Ofili/Desktop/cuersport/modern
```

2. **Create and activate a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Initialize the database and seed sample data:**
```bash
python seed.py
```

5. **Run the development server:**
```bash
python run.py
```

The website will be available at `http://localhost:5000`

## 📚 Routes & Pages

### Public Routes
| Route | Description |
|-------|-------------|
| `/` | Homepage |
| `/about` | About CSAN |
| `/mission` | Mission statement |
| `/vision` | Vision statement |
| `/events` | List all events |
| `/events/<id>` | Event details |
| `/news` | News articles |
| `/news/<id>` | Article details |
| `/gallery` | Photo gallery |
| `/register` | Member registration form |
| `/contact` | Contact form |

### API Routes (HTMX Fragments)
| Route | Description |
|-------|-------------|
| `/api/events?limit=3` | Get events as fragment |
| `/api/news?limit=3` | Get news as fragment |

## 🔧 Database Models

### Member
```python
- id (Integer, PK)
- first_name (String)
- last_name (String)
- email (String, Unique)
- phone (String)
- skill_level (String: beginner, intermediate, advanced)
- state (String)
- created_at (DateTime)
- status (String: pending, approved, rejected)
```

### Event
```python
- id (Integer, PK)
- title (String)
- description (Text)
- date (DateTime)
- location (String)
- image_url (String)
- registration_link (String)
- created_at (DateTime)
- updated_at (DateTime)
```

### News
```python
- id (Integer, PK)
- title (String)
- content (Text)
- excerpt (String)
- image_url (String)
- author (String, default='CSAN')
- created_at (DateTime)
- updated_at (DateTime)
```

### GalleryImage
```python
- id (Integer, PK)
- title (String)
- image_url (String)
- description (Text)
- event_id (Integer, FK)
- created_at (DateTime)
```

### ContactMessage
```python
- id (Integer, PK)
- name (String)
- email (String)
- subject (String)
- message (Text)
- created_at (DateTime)
- status (String: unread, read)
```

## 🎨 Customization

### Change Brand Colors
Edit the color classes in templates. The main color is **Red (red-600)**.

### Add Your Logo
Replace the logo symbol in `navbar.html` with your actual logo:
```html
<div class="w-8 h-8 bg-red-600 rounded-full flex items-center justify-center">
    <span class="text-white font-bold text-sm">♠</span>
</div>
```

### Update Contact Information
Edit `contact/form.html` with actual CSAN contact details.

### Customize the Database
Add new fields to models in `app/models.py` and run migrations.

## 🔐 Environment Variables

Create a `.env` file in the root directory:
```
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///cuesports.db
```

## 📦 Dependencies

- **Flask** (2.3.3) - Web framework
- **Flask-SQLAlchemy** (3.0.5) - ORM
- **python-dotenv** (1.0.0) - Environment variables
- **Tailwind CSS** - Via CDN
- **HTMX** (1.9.10) - Via CDN

## 🛠️ Development Tips

### Add a New Page
1. Create a new route in `app/routes/`
2. Create a template in `app/templates/`
3. Use `{% extends 'base.html' %}` for consistent styling

### Add HTMX Forms
Use the existing forms as templates. Key HTMX attributes:
- `hx-post` - POST to endpoint
- `hx-target` - CSS selector for target element
- `hx-swap` - How to swap (outerHTML, innerHTML, etc.)
- `hx-trigger` - What triggers the request

### Database Management

**Create tables:**
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context(): db.create_all()
```

**Add sample data:**
```bash
python seed.py
```

**Access database shell:**
```bash
python run.py shell
```

## 🚢 Deployment

### Before Deployment
1. Change `FLASK_DEBUG=False` in `.env`
2. Set a strong `SECRET_KEY`
3. Use a production database (PostgreSQL recommended)
4. Set `FLASK_ENV=production`

### Deploy on Replit
1. Create new Replit project
2. Upload project files
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python run.py`

### Deploy on Heroku
```bash
heroku create your-app-name
heroku config:set SECRET_KEY=your-secret-key
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
```

### Deploy on Railway/Render
Follow platform-specific Flask deployment guides.

## 📞 Features in Detail

### Member Registration
- Form validation on server-side
- Prevents duplicate emails
- Returns appropriate success/error fragments
- Admin can approve/reject applications

### Event Management
- Display upcoming events
- Event details page with registration links
- Filter by location or date (extensible)

### News & Blog
- Paginated article listing
- Full article view with related posts
- Author and publication date display

### Contact Form
- Server-side validation
- Saves to database
- Could be extended with email notifications

### Gallery
- Responsive grid layout
- Hover effects on images
- Image titles and descriptions

## 🐛 Troubleshooting

### Database Issues
```bash
# Delete and recreate database
rm cuesports.db
python seed.py
```

### Port Already in Use
```bash
# Use different port
python run.py  # Runs on 5000
# Or change port in run.py
```

### HTMX Not Working
- Check browser console for errors
- Ensure HTMX CDN is loaded
- Check form attributes (hx-post, hx-target, etc.)

## 📄 License

This project is built for the Cue Sports Association of Nigeria.

## 🤝 Contributing

To add features:
1. Create a new branch
2. Make changes
3. Test thoroughly
4. Submit for review

## 📞 Support

For issues or questions, contact:
- Email: poolnigeria@gmail.com
- Admin: admin@cuesports.com.ng

## 🎯 Future Enhancements

- [ ] Email notifications
- [ ] Payment integration
- [ ] Player rankings
- [ ] Live tournament updates
- [ ] Video tutorials
- [ ] Mobile app
- [ ] Admin dashboard
- [ ] Email subscriptions
- [ ] Social media integration
- [ ] Advanced search and filtering

---

**Built with ❤️ for the Cue Sports Association of Nigeria**

Modern, fast, and maintainable. Powered by Flask, HTMX, and Tailwind CSS.
