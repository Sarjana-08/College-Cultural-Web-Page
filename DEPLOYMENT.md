# College Cultural Event Webpage - Streamlit Deployment Guide

## 📋 Project Overview

This project provides a complete, responsive Streamlit-based webpage for showcasing college cultural events. It includes structured content, professional styling, and is ready for deployment.

**Features:**
- ✅ Multi-page navigation (Home, Events, Registration, Contact, Gallery)
- ✅ Responsive design with custom CSS
- ✅ Event filtering and categorization
- ✅ Contact form integration
- ✅ Event schedule display
- ✅ Registration information section

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8 or higher installed
- Git (optional, for cloning)
- Internet connection

### Option 1: Local Installation & Running

#### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd college

# OR manually download and extract the files
```

#### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 4: Run the Streamlit App Locally
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

#### Step 5: Customize Content
Edit `app.py` and modify the `SAMPLE_EVENT_DATA` dictionary with your college information:
- Event name and date
- Venues and contact details
- Events list
- Coordinator information

---

## 🌐 Deployment Options

### Option 2: Deploy on Streamlit Cloud (Easiest & Free)

#### Prerequisites:
- GitHub account
- Project pushed to GitHub repository

#### Steps:

1. **Push your project to GitHub:**
   ```bash
   git add .
   git commit -m "Add college cultural event webpage"
   git push origin main
   ```

2. **Go to Streamlit Cloud:**
   - Visit: https://streamlit.io/cloud
   - Click "Sign in with GitHub"
   - Authorize Streamlit

3. **Deploy your app:**
   - Click "New app"
   - Select your repository
   - Select the branch (main)
   - Select main file path: `app.py`
   - Click "Deploy"

4. **Your app will be live at:**
   ```
   https://your-username-appname.streamlit.app
   ```

#### Cost: **FREE** with generous limits
- Unlimited apps
- Public sharing
- Custom domain option (paid tier)

---

### Option 3: Deploy on Heroku

#### Prerequisites:
- Heroku account (https://www.heroku.com)
- Heroku CLI installed
- GitHub repository with your code

#### Steps:

1. **Create Procfile in project root:**
   ```
   web: streamlit run --server.port=$PORT app.py
   ```

2. **Create .streamlit/config.toml:**
   ```toml
   [server]
   headless = true
   port = $PORT
   enableCORS = false
   ```

3. **Login to Heroku:**
   ```bash
   heroku login
   ```

4. **Create Heroku app:**
   ```bash
   heroku create your-app-name
   ```

5. **Deploy:**
   ```bash
   git push heroku main
   ```

6. **View your app:**
   ```bash
   heroku open
   ```

---

### Option 4: Deploy on AWS (EC2)

#### Steps:

1. **Launch EC2 Instance:**
   - Choose Ubuntu 20.04 or higher
   - Select instance type (t2.micro for testing)
   - Configure security groups (allow ports 80, 443, 8501)

2. **SSH into instance:**
   ```bash
   ssh -i your-key.pem ec2-user@your-instance-ip
   ```

3. **Install Python and dependencies:**
   ```bash
   sudo yum update
   sudo yum install python3 python3-pip git
   ```

4. **Clone your project:**
   ```bash
   git clone your-repo-url
   cd college
   ```

5. **Install requirements:**
   ```bash
   pip3 install -r requirements.txt
   ```

6. **Run with Nginx reverse proxy (recommended):**
   - Configure Nginx as reverse proxy
   - Point to localhost:8501
   - Use SSL certificate (Let's Encrypt)

7. **Run Streamlit:**
   ```bash
   nohup streamlit run app.py --server.port=8501 &
   ```

---

### Option 5: Deploy on PythonAnywhere

1. **Create account:** https://www.pythonanywhere.com

2. **Upload your files:**
   - Use web interface or Git integration

3. **Create Web App:**
   - Choose "Web framework: Other"
   - Configure WSGI with Streamlit

4. **Use Streamlit on PythonAnywhere:**
   ```bash
   pip install --user streamlit
   streamlit run app.py
   ```

---

## 📝 Customization Guide

### 1. Update Event Information
Edit the `SAMPLE_EVENT_DATA` dictionary in `app.py`:

```python
SAMPLE_EVENT_DATA = {
    "event_header": {
        "event_name": "Your Event Name",
        "tagline": "Your Tagline",
        "date": "DD Monthyear, YYYY",
        # ... more details
    },
    # ... other sections
}
```

### 2. Change Colors & Styling
Modify CSS in the `st.markdown()` section at the top:

```python
st.markdown("""
    <style>
        :root {
            --primary-color: #YOUR_COLOR;
            --secondary-color: #YOUR_COLOR;
            --accent-color: #YOUR_COLOR;
        }
        # ... more CSS
    </style>
""", unsafe_allow_html=True)
```

### 3. Add Your College Logo
```python
st.image("path/to/your/logo.png", width=200)
```

### 4. Update Contact Form
Customize the form in the Contact section to:
- Send emails (using SMTP)
- Save to database
- Integrate with third-party forms (Formspree, etc.)

### 5. Add Real Images
Replace placeholder images in the Gallery section:
```python
st.image("your-image-path.jpg", caption="Your Caption")
```

---

## 🔧 Advanced Configuration

### Enable Contact Form Email Notifications

Install additional package:
```bash
pip install python-dotenv
```

Create `.env` file:
```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password
```

Update the form handling code in `app.py` to send emails.

### Add Database Integration

For storing registrations:
```bash
pip install firebase-admin  # or your preferred database
```

### Custom Domain

- **Streamlit Cloud:** Use custom domain feature (paid)
- **Heroku:** Add custom domain in app settings
- **AWS/Others:** Use Route 53 or your DNS provider

---

## 📊 Performance Optimization

1. **Cache data:**
   ```python
   @st.cache_data
   def load_event_data():
       return SAMPLE_EVENT_DATA
   ```

2. **Optimize images:** Compress before uploading

3. **Lazy load content:** Load gallery only when needed

4. **Use CDN:** Serve static assets from CDN

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| App not loading | Check internet connection, verify Python version |
| Port already in use | `streamlit run app.py --server.port=8502` |
| Dependencies missing | `pip install -r requirements.txt` |
| Styling not applying | Clear browser cache (Ctrl+Shift+Del) |
| Images not displaying | Check file paths, use absolute URLs |
| Contact form not working | Verify SMTP settings in `.env` |

---

## 📱 Mobile Responsiveness

The app is fully responsive and will work on:
- Desktop browsers (Chrome, Firefox, Safari, Edge)
- Tablets (iPad, Android tablets)
- Mobile phones (iOS, Android)

Test using browser DevTools or:
```bash
streamlit run app.py --logger.level=debug
```

---

## 📚 File Structure

```
college/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── CONTENT_PROMPT.md        # Content generation guidelines
├── DEPLOYMENT.md            # This file
├── .env                      # Environment variables (optional)
├── .streamlit/
│   └── config.toml          # Streamlit configuration
└── README.md                # Project documentation
```

---

## 🚢 Deployment Comparison Table

| Platform | Cost | Ease | Speed | Custom Domain |
|----------|------|------|-------|---------------|
| Streamlit Cloud | Free | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ✓ (Paid) |
| Heroku | Free/Paid | ⭐⭐⭐⭐ | ⭐⭐⭐ | ✓ |
| AWS | Paid | ⭐⭐ | ⭐⭐⭐⭐⭐ | ✓ |
| PythonAnywhere | Free/Paid | ⭐⭐⭐ | ⭐⭐⭐ | ✓ |
| DigitalOcean | Paid | ⭐⭐⭐ | ⭐⭐⭐⭐ | ✓ |

---

## ✅ Final Checklist Before Going Live

- [ ] All college details updated
- [ ] Events information verified
- [ ] Contact information correct
- [ ] Images optimized and working
- [ ] Contact form tested
- [ ] Mobile view tested
- [ ] Links checked (registration, social media)
- [ ] Typos and grammar checked
- [ ] Custom domain configured (if applicable)
- [ ] SSL certificate installed (production)

---

## 📞 Support & Resources

- **Streamlit Documentation:** https://docs.streamlit.io
- **Streamlit Community:** https://discuss.streamlit.io
- **Python Documentation:** https://docs.python.org
- **GitHub:** https://github.com/streamlit/streamlit

---

## 📄 License

This project is open source and available for educational use.

---

## 🤝 Contributing

Feel free to fork, modify, and customize this template for your college events!

---

**Last Updated:** March 2024
**Version:** 1.0.0
