# 🔧 Advanced Customization Guide

For developers who want to extend and customize the College Cultural Event webpage beyond basic configuration.

---

## 📦 Installation of Additional Packages

### Popular Extensions

```bash
# For database support
pip install firebase-admin          # Firebase Realtime Database
pip install sqlalchemy              # SQL databases
pip install psycopg2                # PostgreSQL support

# For email functionality
pip install python-dotenv
pip install secure-smtplib

# For data handling
pip install pandas
pip install numpy

# For advanced styling
pip install streamlit-lottie        # Animations
pip install streamlit-option-menu   # Advanced menu
pip install streamlit-authenticator # Authentication

# For payments (if needed)
pip install stripe
pip install razorpay
```

---

## 🔐 Add Authentication

### Using streamlit-authenticator

```python
import streamlit_authenticator as stauth
import yaml

# In secrets.toml or .env
[credentials]
usernames:
  admin:
    email: admin@college.edu
    name: Admin User
    password: $2b$12$... # Hashed password

# In your app
import streamlit_authenticator as stauth

authenticator = stauth.Authenticate(
    credentials,
    "cookie_name",
    "cookie_key",
    cookie_expiry_days=30,
)

name, authentication_status, username = authenticator.login("Login", "main")

if authentication_status:
    # Show admin panel
    st.write(f"Welcome {name}!")
elif authentication_status is False:
    st.error("Username/password is incorrect")
```

---

## 💾 Database Integration

### Firebase Realtime Database

```python
import firebase_admin
from firebase_admin import db, credentials

# Initialize Firebase
cred = credentials.Certificate("path/to/serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://your-project.firebaseio.com'
})

# Save registration
def save_registration(name, email, events):
    ref = db.reference('registrations')
    ref.push().set({
        'name': name,
        'email': email,
        'events': events,
        'timestamp': datetime.datetime.now().isoformat()
    })

# Retrieve registrations
def get_registrations():
    ref = db.reference('registrations')
    return ref.get()
```

### SQLite (Local Database)

```python
import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('events.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            events TEXT,
            timestamp DATETIME,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_registration(name, email, events):
    conn = sqlite3.connect('events.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO registrations (name, email, events, timestamp, status)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, email, ','.join(events), datetime.now(), 'pending'))
    conn.commit()
    conn.close()
```

---

## 📧 Email Integration

### Send Email Notifications

```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

def send_email(recipient, subject, body):
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", 587))
    
    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = recipient
    
    part = MIMEText(body, "html")
    message.attach(part)
    
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, recipient, message.as_string())
        server.quit()
        return True
    except Exception as e:
        st.error(f"Failed to send email: {e}")
        return False

# Usage in your app
def handle_registration(name, email, events):
    save_registration(name, email, events)
    
    body = f"""
    <html>
        <body>
            <h2>Registration Confirmed!</h2>
            <p>Dear {name},</p>
            <p>Your registration for the following events has been confirmed:</p>
            <ul>
                {''.join([f'<li>{event}</li>' for event in events])}
            </ul>
            <p>See you at the event!</p>
        </body>
    </html>
    """
    
    send_email(email, "Event Registration Confirmed", body)
```

---

## 🎨 Advanced Styling

### Custom CSS with Streamlit Theming

```python
import streamlit as st

# Dark mode toggle
st.sidebar.title("⚙️ Settings")
theme = st.sidebar.selectbox("Theme", ["Light", "Dark"])

if theme == "Dark":
    st.markdown("""
        <style>
            :root {
                color-scheme: dark;
            }
            .stApp {
                background-color: #1a1a1a;
                color: #ffffff;
            }
        </style>
    """, unsafe_allow_html=True)

# Custom card component
def create_card(title, content, color="#f0f2f6"):
    st.markdown(f"""
        <div style="
            background-color: {color};
            border-radius: 10px;
            padding: 20px;
            margin: 10px 0;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        ">
            <h3>{title}</h3>
            <p>{content}</p>
        </div>
    """, unsafe_allow_html=True)
```

---

## 🎬 Add Animations

### Using Streamlit Lottie

```bash
pip install streamlit-lottie
```

```python
import streamlit_lottie
import requests

def load_lottie_url(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# In your app
lottie_url = "https://assets9.lottiefiles.com/packages/lf20_jcikwtux.json"
lottie_json = load_lottie_url(lottie_url)

if lottie_json:
    streamlit_lottie.st_lottie(lottie_json)
```

---

## 📊 Data Analytics

### Track Event Participation

```python
import pandas as pd
import plotly.express as px

def show_analytics():
    # Get registration data
    registrations = get_registrations()
    
    # Convert to DataFrame
    df = pd.DataFrame(registrations)
    
    # Event participation
    event_counts = df['events'].str.split(',').explode().value_counts()
    
    fig = px.bar(
        event_counts,
        title="Event Participation Statistics",
        labels={'index': 'Event', 'value': 'Registrations'}
    )
    st.plotly_chart(fig)
    
    # Statistics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Registrations", len(df))
    with col2:
        st.metric("Total Events", len(event_counts))
    with col3:
        st.metric("Active Participants", df['status'].value_counts().get('confirmed', 0))
```

---

## 🔗 API Integration

### Create Admin Dashboard

```python
import streamlit as st
import pandas as pd

def admin_dashboard():
    st.title("📊 Admin Dashboard")
    
    if 'admin' not in st.session_state or not st.session_state.admin:
        st.error("Access Denied")
        return
    
    tab1, tab2, tab3 = st.tabs(["Registrations", "Events", "Settings"])
    
    with tab1:
        st.subheader("Recent Registrations")
        registrations = get_registrations()
        df = pd.DataFrame(registrations)
        st.dataframe(df)
        
        # Export option
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name="registrations.csv",
            mime="text/csv"
        )
    
    with tab2:
        st.subheader("Event Management")
        # Add event functionality
        new_event = st.text_input("Add new event")
        if st.button("Add Event"):
            # Save new event
            st.success("Event added!")
    
    with tab3:
        st.subheader("Settings")
        event_capacity = st.number_input("Default Event Capacity", value=50)
        # More settings...
```

---

## 🔄 Session State Management

```python
import streamlit as st

# Initialize session state
if 'registrations' not in st.session_state:
    st.session_state.registrations = []

if 'selected_events' not in st.session_state:
    st.session_state.selected_events = []

def register_for_events():
    events = st.multiselect("Select Events", [e['name'] for e in SAMPLE_EVENT_DATA['featured_events']])
    
    if st.button("Register"):
        st.session_state.selected_events = events
        st.success("Registered successfully!")
        st.balloons()
```

---

## 🧪 Testing Your App

```python
# tests/test_app.py
import pytest
import streamlit as st
from app import CONTENT_PROMPT, SAMPLE_EVENT_DATA

def test_event_data_structure():
    """Test that event data has required fields"""
    assert 'event_header' in SAMPLE_EVENT_DATA
    assert 'featured_events' in SAMPLE_EVENT_DATA
    assert 'contact_information' in SAMPLE_EVENT_DATA

def test_event_completeness():
    """Test that each event has required fields"""
    for event in SAMPLE_EVENT_DATA['featured_events']:
        assert 'name' in event
        assert 'category' in event
        assert 'time' in event
        assert 'description' in event

def test_contact_info():
    """Test contact information"""
    contact = SAMPLE_EVENT_DATA['contact_information']
    assert 'email' in contact
    assert 'phone' in contact
```

Run tests with:
```bash
pip install pytest
pytest tests/
```

---

## 🚀 Performance Optimization

### Caching

```python
import streamlit as st

@st.cache_data
def load_event_data():
    """Cache this function - runs only once"""
    return SAMPLE_EVENT_DATA

@st.cache_data
def get_registrations():
    """Cache registrations for 1 hour"""
    return fetch_registrations_from_db()

@st.cache_resource
def init_database():
    """Cache database connection"""
    return sqlite3.connect('events.db')
```

### Image Optimization

```python
from PIL import Image
import io

def optimize_image(image_path, quality=85):
    """Reduce image size"""
    img = Image.open(image_path)
    
    # Convert to RGB if needed
    if img.mode == 'RGBA':
        img = img.convert('RGB')
    
    # Compress
    img.save('optimized.jpg', quality=quality, optimize=True)

# In app
st.image("optimized.jpg")
```

---

## 🐳 Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t event-website .
docker run -p 8501:8501 event-website
```

---

## 📚 Resources

- **Streamlit Advanced Concepts:** https://docs.streamlit.io/library/advanced-features
- **Streamlit Component Gallery:** https://streamlit.io/components
- **Python Web Development:** https://www.fullstackpython.com
- **Deployment Methods:** https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app

---

## 💡 Pro Tips

1. **Use st.cache_data** for expensive computations
2. **Session state** for user interactions
3. **Secrets management** for sensitive data
4. **Error handling** with try-except blocks
5. **Testing** before deployment
6. **Monitoring** in production
7. **Version control** with git

---

**Happy developing! 🚀**
