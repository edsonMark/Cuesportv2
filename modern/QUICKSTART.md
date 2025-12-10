# Quick Start Guide - CSAN Website

Get the CSAN website up and running in 5 minutes!

## ⚡ Quick Setup (macOS)

### Step 1: Navigate to Project
```bash
cd /Users/Edson.Ofili/Desktop/cuersport/modern
```

### Step 2: Run Setup Script
```bash
chmod +x setup.sh
./setup.sh
```

This automatically:
- Creates a virtual environment
- Installs all dependencies
- Initializes the database with sample data

### Step 3: Start the Server
```bash
source venv/bin/activate
python run.py
```

### Step 4: Visit the Website
Open your browser and go to:
```
http://localhost:5000
```

## 📍 Key Pages to Test

| URL | Purpose |
|-----|---------|
| `http://localhost:5000/` | Home page |
| `http://localhost:5000/register` | Member registration |
| `http://localhost:5000/events` | Upcoming events |
| `http://localhost:5000/news` | News articles |
| `http://localhost:5000/gallery` | Photo gallery |
| `http://localhost:5000/contact` | Contact form |
| `http://localhost:5000/about` | About CSAN |

## 🧪 Test HTMX Forms

### Register as Member
1. Go to `http://localhost:5000/register`
2. Fill in the form
3. Click "Register Now"
4. Watch the form get replaced with success message (HTMX in action!)

### Send Contact Message
1. Go to `http://localhost:5000/contact`
2. Fill in the contact form
3. Click "Send Message"
4. See the success notification (HTMX response)

## 📦 What's Included

✅ **Modern Frontend**
- Tailwind CSS for beautiful, responsive design
- HTMX for interactive forms without page reloads
- Mobile-first responsive layout

✅ **Dynamic Backend**
- Flask with SQLAlchemy ORM
- Multiple routes and blueprints
- Server-side form validation

✅ **Database Features**
- Member registration system
- Event/tournament management
- News and blog system
- Photo gallery
- Contact message storage

✅ **Production Ready**
- Modular template structure
- Reusable components
- Proper error handling
- Database models with relationships

## 🔧 Common Tasks

### Access Database Shell
```bash
python run.py shell
```

Then you can:
```python
from app.models import Event, News, Member
events = Event.query.all()
members = Member.query.count()
```

### Add Sample Data
```bash
python seed.py
```

### Reset Database
```bash
rm cuesports.db
python seed.py
```

### Stop the Server
Press `Ctrl+C` in the terminal

### Deactivate Virtual Environment
```bash
deactivate
```

## 📂 Project Structure Quick Reference

```
modern/
├── app/                          # Main application
│   ├── models.py                 # Database models
│   ├── routes/                   # API routes
│   ├── templates/                # HTML templates
│   └── static/                   # CSS, JS, images
├── run.py                        # Start the server
├── seed.py                       # Add sample data
├── setup.sh                      # Setup script
└── README.md                     # Full documentation
```

## 🎨 Customize for Your Needs

### Change Brand Color
Search for `red-600` in templates and change to your preferred color.

### Update Contact Info
Edit `app/templates/contact/form.html` with real contact details.

### Add Your Events
Use the Flask shell or admin panel to add real events.

### Customize Home Page
Edit `app/templates/index.html` - it's all standard HTML!

## 📱 Responsive Testing

The site works on:
- ✅ Desktop (1920px+)
- ✅ Tablet (768px - 1024px)
- ✅ Mobile (320px - 767px)

Test on mobile: Open DevTools (F12) → Toggle device toolbar

## 🐛 Something Broken?

### Port Already in Use
```bash
# Find what's using port 5000
lsof -i :5000
# Kill it
kill -9 <PID>
```

### Database Locked
```bash
rm cuesports.db
python seed.py
```

### Import Errors
```bash
pip install -r requirements.txt
```

## 🚀 Next Steps

1. **Customize the design** - Edit colors, fonts in templates
2. **Add your content** - Update images, text, links
3. **Configure email** - Add email notifications for forms
4. **Deploy** - Host on Heroku, Railway, or Render
5. **Add features** - See DEVELOPMENT.md for examples

## 📚 Learning Resources

- **Flask Docs**: https://flask.palletsprojects.com/
- **HTMX Guide**: https://htmx.org/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **SQLAlchemy**: https://docs.sqlalchemy.org/

## 💬 Need Help?

Check these files:
- `README.md` - Complete documentation
- `DEVELOPMENT.md` - Advanced development guide
- `app/routes/*.py` - Example route implementations
- `app/templates/` - Example templates

## 🎯 Success Checklist

- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database initialized (`python seed.py`)
- [ ] Server running (`python run.py`)
- [ ] Homepage loads in browser
- [ ] Register form works with HTMX
- [ ] Contact form works with HTMX
- [ ] All links navigate correctly

**You're ready to go!** 🎉

---

**Built with Flask, HTMX, and Tailwind CSS for the Cue Sports Association of Nigeria**
