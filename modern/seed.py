"""
Database seed script - Create sample data for development
"""
from datetime import datetime, timedelta
from app import create_app, db
from app.models import Event, News, GalleryImage, Member, ContactMessage

app = create_app()

with app.app_context():
    # Clear existing data
    db.session.query(Event).delete()
    db.session.query(News).delete()
    db.session.query(GalleryImage).delete()
    
    # Create sample events
    events = [
        Event(
            title="Lagos Open Championship 2025",
            description="The premier pool championship event in Lagos. Featuring the best players from across Nigeria. Multiple categories: Open, Ladies, Masters, and Youth divisions.",
            date=datetime.utcnow() + timedelta(days=30),
            location="Ikeja, Lagos",
            image_url="https://via.placeholder.com/600x400?text=Lagos+Championship",
            registration_link="https://forms.gle/KQLcBkM3aj9YLKQA6"
        ),
        Event(
            title="Regional Snooker League - Abuja",
            description="Regional snooker competition featuring teams from Abuja and surrounding areas. Single and double elimination rounds. Prizes for top 3 teams.",
            date=datetime.utcnow() + timedelta(days=45),
            location="Abuja, FCT",
            image_url="https://via.placeholder.com/600x400?text=Abuja+Snooker",
            registration_link="https://forms.gle/KQLcBkM3aj9YLKQA6"
        ),
        Event(
            title="Youth Development Tournament",
            description="Supporting the next generation of cue sports players. Open to all players under 21 years old. Includes coaching sessions and mentorship opportunities.",
            date=datetime.utcnow() + timedelta(days=60),
            location="Port Harcourt, Rivers",
            image_url="https://via.placeholder.com/600x400?text=Youth+Tournament"
        ),
    ]
    db.session.add_all(events)
    
    # Create sample news
    news_articles = [
        News(
            title="CSAN Launches New Training Academy",
            excerpt="We're excited to announce the launch of our comprehensive training academy to develop young talent in cue sports.",
            content="""CSAN is thrilled to announce the launch of our new Training Academy, a comprehensive program designed to develop world-class cue sports players in Nigeria.

The academy will offer:
- Professional coaching from international certified trainers
- Structured skill development programs
- Mental and physical conditioning
- Competition experience through sanctioned tournaments
- Mentorship from experienced professionals

This is a major milestone in our mission to elevate cue sports in Nigeria. The academy will be open to players of all skill levels, from beginners to advanced competitors.""",
            author="CSAN Admin",
            image_url="https://via.placeholder.com/600x400?text=Training+Academy"
        ),
        News(
            title="Nigerian Players Compete in African Championships",
            excerpt="Three Nigerian players represented CSAN at the All African Pool Association championships held in Cairo.",
            content="""CSAN is proud to report that three of our top players recently represented Nigeria at the All African Pool Association (AAPA) Championships in Cairo, Egypt.

Our representatives:
- Chukwudi Okonkwo (Open Category)
- Amara Diallo (Ladies Category)
- Seun Adeleke (Youth Category)

All three players put in impressive performances, competing against the best players from across Africa. While they didn't bring home medals this time, their participation represents a significant step forward in international representation for Nigerian cue sports.

This is just the beginning. We're committed to developing more world-class players who can compete and excel on the international stage.""",
            author="CSAN Admin"
        ),
        News(
            title="Membership Drive Success: 500 New Members",
            excerpt="CSAN celebrates reaching 500 registered members following a successful nationwide membership drive.",
            content="""In celebration of our commitment to growing cue sports in Nigeria, CSAN has successfully registered over 500 members in the past year.

This milestone represents:
- Strong community support for our mission
- Growing recognition of cue sports in Nigeria
- Diverse participation across all skill levels

We're grateful to all our members and supporters who have made this possible. Their dedication and passion for the sport inspire us to continue working towards our vision of making Nigeria a leading force in African cue sports.

Thank you for being part of the CSAN family!""",
            author="CSAN Admin"
        ),
    ]
    db.session.add_all(news_articles)
    
    # Create sample gallery images
    gallery_images = [
        GalleryImage(
            title="Championships Final Match",
            image_url="https://via.placeholder.com/600x600?text=Championships",
            description="Exciting moment from the championship final match"
        ),
        GalleryImage(
            title="Team Photo - Lagos Event",
            image_url="https://via.placeholder.com/600x600?text=Team+Photo",
            description="Participants at the Lagos regional championship"
        ),
        GalleryImage(
            title="Youth Tournament Winners",
            image_url="https://via.placeholder.com/600x600?text=Youth+Winners",
            description="Winners of the youth development tournament"
        ),
        GalleryImage(
            title="Training Session",
            image_url="https://via.placeholder.com/600x600?text=Training",
            description="Players during coaching and training session"
        ),
    ]
    db.session.add_all(gallery_images)
    
    db.session.commit()
    print("✅ Database seeded successfully!")
    print(f"   - {len(events)} events created")
    print(f"   - {len(news_articles)} news articles created")
    print(f"   - {len(gallery_images)} gallery images created")
