import streamlit as st
import json
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="College Cultural Event",
    page_icon="🎭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add custom CSS for styling
st.markdown("""
    <style>
        :root {
            --primary-color: #0066cc;
            --secondary-color: #ff6b6b;
            --accent-color: #ffd700;
        }
        
        .header {
            text-align: center;
            padding: 2rem;
            background: linear-gradient(135deg, #0066cc 0%, #ff6b6b 100%);
            border-radius: 10px;
            color: white;
            margin-bottom: 2rem;
        }
        
        .event-card {
            background: white;
            border-left: 5px solid #0066cc;
            padding: 1.5rem;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            margin: 1rem 0;
        }
        
        .section-title {
            color: #0066cc;
            font-size: 1.8rem;
            font-weight: bold;
            margin: 2rem 0 1rem 0;
            border-bottom: 3px solid #ffd700;
            padding-bottom: 0.5rem;
        }
        
        .info-box {
            background: #f0f2f6;
            padding: 1.5rem;
            border-radius: 8px;
            margin: 1rem 0;
            border-left: 4px solid #ff6b6b;
        }
        
        .event-item {
            background: white;
            padding: 1rem;
            margin: 0.5rem 0;
            border-radius: 5px;
            border-left: 4px solid #ffd700;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
    </style>
""", unsafe_allow_html=True)

# Define the content prompt and sample data
CONTENT_PROMPT = """
Generate a comprehensive college cultural event webpage content with the following structure:

1. EVENT HEADER
   - Event Name: [Include a catchy, memorable title]
   - Event Tagline: [Short, inspiring tagline]
   - Event Date: [Specific date and time]
   - Venue: [Complete venue details with location]

2. EVENT DESCRIPTION
   - Provide a 2-3 paragraph description of the event's purpose and significance
   - Highlight the cultural importance and student engagement aspect

3. FEATURED EVENTS
   List 5-8 cultural and competitive events with:
   - Event name
   - Category (Performance/Competition)
   - Time slot
   - Brief description (1-2 lines)
   - Participation requirements

4. REGISTRATION DETAILS
   - Registration Start and End dates
   - Registration Fee (if applicable)
   - How to register (step-by-step)
   - Link to registration form
   - Capacity per event

5. CONTACT INFORMATION
   - Event Coordinator Name and Title
   - Email Address
   - Phone Number
   - Office Location
   - Social Media Links

Ensure the content is:
- Engaging and professional
- Clear and well-organized
- Accessible to all students
- Inspiring cultural participation
"""

# Sample structured event data
SAMPLE_EVENT_DATA = {
    "event_header": {
        "event_name": "Spectrum 2024 - College Cultural Fest",
        "tagline": "Celebrating Diversity, Embracing Culture, Creating Memories",
        "date": "15th April, 2024",
        "time": "9:00 AM - 6:00 PM",
        "venue": "Main Campus Auditorium & Sports Ground",
        "location": "College Address: 123 University Lane, Tech City, 560001"
    },
    "event_description": {
        "main": "Spectrum is our flagship college cultural event, bringing together students from diverse backgrounds to celebrate the rich tapestry of cultures within our institution. This year's theme 'Unity in Diversity' aims to foster cultural exchange, artistic expression, and community bonding. The event showcases talents across music, dance, drama, comedy, and competitive events, providing a platform for students to display their skills and creativity.",
        "significance": "Beyond performances, Spectrum promotes inclusivity, cross-cultural understanding, and personal development. It creates memories that last a lifetime while strengthening the college community."
    },
    "featured_events": [
        {
            "name": "Classical Dance",
            "category": "Performance",
            "time": "10:00 AM - 12:00 PM",
            "description": "Showcase of Indian classical dance forms including Bharatanatyam, Kathak, and Kathakali.",
            "requirements": "Solo or group participation. Pre-registration mandatory."
        },
        {
            "name": "Band Performance",
            "category": "Performance",
            "time": "12:30 PM - 2:00 PM",
            "description": "Rock, pop, and fusion music performances by college bands.",
            "requirements": "Minimum 3 members. Equipment provided by organizers."
        },
        {
            "name": "Comedy Night",
            "category": "Performance",
            "time": "2:30 PM - 4:00 PM",
            "description": "Stand-up comedy acts featuring humor, observations, and entertainment.",
            "requirements": "Individual acts only. 5-10 minute time limit per performer."
        },
        {
            "name": "Coding Challenge",
            "category": "Competition",
            "time": "10:00 AM - 1:00 PM",
            "description": "Online competitive programming challenge testing problem-solving skills.",
            "requirements": "Individual or team (2-3 members). Laptops provided."
        },
        {
            "name": "Quiz Night",
            "category": "Competition",
            "time": "3:00 PM - 5:00 PM",
            "description": "General knowledge and subject-specific quiz competitions across multiple categories.",
            "requirements": "Team of 2-3 members. General knowledge and specialized categories available."
        },
        {
            "name": "Fashion Show",
            "category": "Performance",
            "time": "4:30 PM - 6:00 PM",
            "description": "Cultural and contemporary fashion display featuring student designs and traditions.",
            "requirements": "Interested models and designers to register by 5th April."
        },
        {
            "name": "Photography Contest",
            "category": "Competition",
            "time": "Till 10th April",
            "description": "Capture campus life and cultural moments - submit your best shots.",
            "requirements": "Digital format. Max 3 entries per participant. Theme-based categories."
        },
        {
            "name": "Debate Competition",
            "category": "Competition",
            "time": "11:00 AM - 2:00 PM",
            "description": "Parliamentary debate on contemporary and cultural topics.",
            "requirements": "Team of 4. Pre-registered teams only."
        }
    ],
    "registration_details": {
        "registration_start": "25th March, 2024",
        "registration_end": "10th April, 2024",
        "fee": "Free for all registered students",
        "how_to_register": [
            "Visit the college portal: www.collegee.edu/spectrum",
            "Create an account with your college email ID",
            "Select events you wish to participate in",
            "Fill in participant details",
            "Submit and receive confirmation"
        ],
        "link": "https://collegeedu.in/spectrum-registration",
        "capacity_per_event": "Varies (10-50 participants per event)"
    },
    "contact_information": {
        "coordinator_name": "Dr. Arun Kumar",
        "title": "Event Coordinator & Student Affairs Manager",
        "email": "spectum2024@collegeedu.in",
        "phone": "+91-98765-43210",
        "office": "Student Activity Center, Building A, Room 105",
        "social_media": {
            "instagram": "@spectrum_collegeculturalest",
            "facebook": "Spectrum - College Cultural Event",
            "twitter": "@spectrumcft2024"
        }
    }
}

# Sidebar Navigation
st.sidebar.title("🎭 Navigation")
page = st.sidebar.radio(
    "Select a section:",
    ["Home", "Featured Events", "Registration", "Contact", "Gallery"]
)

# HOME PAGE
if page == "Home":
    # Header
    st.markdown(f"""
        <div class="header">
            <h1>{SAMPLE_EVENT_DATA['event_header']['event_name']}</h1>
            <h3>{SAMPLE_EVENT_DATA['event_header']['tagline']}</h3>
        </div>
    """, unsafe_allow_html=True)
    
    # Key Information
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📅 Date", SAMPLE_EVENT_DATA['event_header']['date'])
    with col2:
        st.metric("⏰ Time", SAMPLE_EVENT_DATA['event_header']['time'])
    with col3:
        st.metric("📍 Venue", SAMPLE_EVENT_DATA['event_header']['venue'])
    with col4:
        st.metric("🎪 Total Events", len(SAMPLE_EVENT_DATA['featured_events']))
    
    # About section
    st.markdown('<div class="section-title">📋 About the Event</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.info(SAMPLE_EVENT_DATA['event_description']['main'])
    with col2:
        st.success(f"**Why Attend?**\n\n{SAMPLE_EVENT_DATA['event_description']['significance']}")
    
    # Quick Stats
    st.markdown('<div class="section-title">📊 Quick Stats</div>', unsafe_allow_html=True)
    
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.metric("Performance Events", len([e for e in SAMPLE_EVENT_DATA['featured_events'] if e['category'] == 'Performance']))
    with stat_col2:
        st.metric("Competitions", len([e for e in SAMPLE_EVENT_DATA['featured_events'] if e['category'] == 'Competition']))
    with stat_col3:
        st.metric("Expected Participants", "500+")
    with stat_col4:
        st.metric("Registration Fee", "FREE")

# FEATURED EVENTS PAGE
elif page == "Featured Events":
    st.markdown('<div class="section-title">🎪 Featured Events</div>', unsafe_allow_html=True)
    
    # Filter by category
    categories = ["All"] + list(set([e['category'] for e in SAMPLE_EVENT_DATA['featured_events']]))
    selected_category = st.selectbox("Filter by Category:", categories)
    
    # Display events
    filtered_events = SAMPLE_EVENT_DATA['featured_events']
    if selected_category != "All":
        filtered_events = [e for e in filtered_events if e['category'] == selected_category]
    
    for event in filtered_events:
        st.markdown(f"""
            <div class="event-card">
                <h4>🎭 {event['name']}</h4>
                <p><strong>Category:</strong> {event['category']}</p>
                <p><strong>Time:</strong> {event['time']}</p>
                <p><strong>Description:</strong> {event['description']}</p>
                <p><strong>Requirements:</strong> {event['requirements']}</p>
            </div>
        """, unsafe_allow_html=True)

# REGISTRATION PAGE
elif page == "Registration":
    st.markdown('<div class="section-title">📝 Registration</div>', unsafe_allow_html=True)
    
    reg_details = SAMPLE_EVENT_DATA['registration_details']
    
    # Registration timeline
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info(f"**Registration Opens**\n{reg_details['registration_start']}")
    with col2:
        st.warning(f"**Registration Closes**\n{reg_details['registration_end']}")
    with col3:
        st.success(f"**Registration Fee**\n{reg_details['fee']}")
    
    # How to register
    st.markdown('<div class="section-title">📌 How to Register</div>', unsafe_allow_html=True)
    
    for i, step in enumerate(reg_details['how_to_register'], 1):
        st.markdown(f"**Step {i}:** {step}")
    
    # Registration button
    st.markdown(f"""
        <div class="info-box">
            <h3>🔗 Registration Portal</h3>
            <p><strong>Link:</strong> {reg_details['link']}</p>
            <p><strong>Capacity Per Event:</strong> {reg_details['capacity_per_event']}</p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🎯 Open Registration Portal", key="reg_button"):
        st.info("Redirecting to registration portal...")

# CONTACT PAGE
elif page == "Contact":
    st.markdown('<div class="section-title">📞 Contact Information</div>', unsafe_allow_html=True)
    
    contact = SAMPLE_EVENT_DATA['contact_information']
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
            <div class="info-box">
                <h4>Event Coordinator</h4>
                <p><strong>Name:</strong> {contact['coordinator_name']}</p>
                <p><strong>Title:</strong> {contact['title']}</p>
                <p><strong>Office:</strong> {contact['office']}</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="info-box">
                <h4>Contact Details</h4>
                <p><strong>📧 Email:</strong> {contact['email']}</p>
                <p><strong>📱 Phone:</strong> {contact['phone']}</p>
            </div>
        """, unsafe_allow_html=True)
    
    # Social Media
    st.markdown('<div class="section-title">📱 Follow Us</div>', unsafe_allow_html=True)
    
    social_col1, social_col2, social_col3 = st.columns(3)
    
    with social_col1:
        st.write(f"📷 **Instagram**\n{contact['social_media']['instagram']}")
    with social_col2:
        st.write(f"👍 **Facebook**\n{contact['social_media']['facebook']}")
    with social_col3:
        st.write(f"🐦 **Twitter**\n{contact['social_media']['twitter']}")
    
    # Contact form
    st.markdown('<div class="section-title">✉️ Send a Message</div>', unsafe_allow_html=True)
    
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        subject = st.text_input("Subject")
        message = st.text_area("Message")
        submitted = st.form_submit_button("Send Message")
        
        if submitted:
            st.success("Thank you! Your message has been sent successfully.")

# GALLERY PAGE
elif page == "Gallery":
    st.markdown('<div class="section-title">🖼️ Event Gallery</div>', unsafe_allow_html=True)
    
    st.info("📸 Gallery Coming Soon!\n\nImages from previous events and behind-the-scenes moments will be displayed here.")
    
    # Placeholder gallery
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.image("https://via.placeholder.com/300x300?text=Dance+Performance", caption="Classical Dance")
    with col2:
        st.image("https://via.placeholder.com/300x300?text=Band+Show", caption="Band Performance")
    with col3:
        st.image("https://via.placeholder.com/300x300?text=Comedy+Night", caption="Comedy Night")
    
    col4, col5, col6 = st.columns(3)
    
    with col4:
        st.image("https://via.placeholder.com/300x300?text=Coding+Challenge", caption="Coding Challenge")
    with col5:
        st.image("https://via.placeholder.com/300x300?text=Quiz+Event", caption="Quiz Competition")
    with col6:
        st.image("https://via.placeholder.com/300x300?text=Fashion+Show", caption="Fashion Show")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; padding: 2rem; color: #666;">
        <p>© 2024 College Cultural Event - Spectrum. All rights reserved.</p>
        <p>Designed with ❤️ for students and the college community.</p>
    </div>
""", unsafe_allow_html=True)
