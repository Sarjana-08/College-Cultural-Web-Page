# College Cultural Event Webpage 🎭

A professional, fully-responsive Streamlit-based webpage for showcasing College Cultural Events. Includes event details, registration information, and contact management.

## ✨ Features

- **📱 Responsive Design** - Works seamlessly on desktop, tablet, and mobile
- **🎯 Multi-Page Navigation** - Home, Events, Registration, Contact, Gallery sections
- **🎨 Professional Styling** - Custom CSS with gradient headers and styled components
- **📊 Event Display** - Categorized events with detailed information
- **📋 Registration Info** - Clear registration process and timeline
- **💬 Contact Form** - Built-in contact form for inquiries
- **🖼️ Gallery Section** - Showcase event photos and memories
- **🔍 Event Filtering** - Filter events by category (Performance/Competition)

## 📋 Project Structure

```
college/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python package dependencies
├── CONTENT_PROMPT.md          # Guidelines for content generation
├── DEPLOYMENT.md              # Deployment instructions
├── README.md                  # This file
└── Streamlit Configuration/
    └── .streamlit/config.toml  # Streamlit settings (create if needed)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone or extract this project**
   ```bash
   cd college
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Activate it
   # Windows:
   venv\Scripts\activate
   
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   - Navigate to `http://localhost:8501`
   - The app will open automatically

## 📝 Updating Your Event Information

Edit the `SAMPLE_EVENT_DATA` dictionary in `app.py` to customize:

- **Event Header**: Name, tagline, date, time, venue
- **Event Description**: Main content about your event
- **Featured Events**: List of events with details
- **Registration Details**: Timeline, fees, how to register
- **Contact Information**: Coordinator details and social media

## 🎨 Customization

### Change Colors
Edit the CSS section at the top of `app.py`:
```python
--primary-color: #0066cc;      # Change this
--secondary-color: #ff6b6b;    # And this
--accent-color: #ffd700;       # And this
```

### Add Your College Logo
```python
st.image("path/to/your/logo.png", width=200)
```

### Update Events
Modify the `featured_events` list in `SAMPLE_EVENT_DATA`:
```python
{
    "name": "Event Name",
    "category": "Performance",
    "time": "10:00 AM - 12:00 PM",
    "description": "Event description",
    "requirements": "Participation requirements"
}
```

## 🌐 Deploy Your Website

### Option 1: Streamlit Cloud (Easiest - Free)
1. Push code to GitHub
2. Go to https://streamlit.io/cloud
3. Click "New app"
4. Select your repository and `app.py`
5. Done! Your app is live

### Option 2: Heroku
See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions

### Option 3: AWS, PythonAnywhere, etc.
Refer to [DEPLOYMENT.md](DEPLOYMENT.md) for complete guide

## 📋 Content Generation Prompt

For AI-based content generation, see [CONTENT_PROMPT.md](CONTENT_PROMPT.md) for detailed prompts to generate structured college event content using ChatGPT, Claude, or similar AI models.

## 🎯 Navigation Guide

### Home Page
- Event title and key information
- Event description
- Quick statistics
- Countdown timer info

### Featured Events
- Browse all events by category
- Filter by Performance/Competition
- Detailed event information
- Requirements and time slots

### Registration
- Registration timeline
- Step-by-step registration guide
- Link to registration portal
- Event capacity information

### Contact
- Coordinator contact details
- Social media links
- Contact form
- Office location

### Gallery
- Event photos and memories
- Past event highlights
- Media showcase

## 🔧 Requirements

```
streamlit>=1.28.0
python-dotenv>=0.19.0
```

## 📱 Browser Compatibility

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## 🐛 Troubleshooting

**Issue**: Port already in use
```bash
streamlit run app.py --server.port=8502
```

**Issue**: Requirements not installing
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

**Issue**: App not responsive
- Clear browser cache (Ctrl+Shift+Delete)
- Hard refresh (Ctrl+F5 or Cmd+Shift+R)

## 📚 Documentation

- [Streamlit Documentation](https://docs.streamlit.io)
- [Deployment Guide](DEPLOYMENT.md)
- [Content Prompt Guide](CONTENT_PROMPT.md)

## 💡 Tips & Best Practices

1. **Keep content updated** - Regular maintenance ensures accuracy
2. **Test on mobile** - Use browser DevTools or real device
3. **Optimize images** - Compress before uploading
4. **Backup your data** - Keep copies of event information
5. **Monitor traffic** - Check Streamlit Cloud dashboard for usage

## 📊 Sample Event Data Included

The app comes pre-populated with example data including:
- Spectrum 2024 Cultural Fest
- 8 sample events (Dance, Band, Comedy, Coding, Quiz, etc.)
- Complete coordinator details
- Registration information
- Contact methods

## 🔄 Updates & Improvements

Future enhancements could include:
- Email notifications for registration
- Database integration for storing registrations
- Event attendance tracking
- Leaderboard for competitions
- Live event updates
- Video integration
- QR code registration

## 🤝 Contributing

Feel free to:
- Customize the design
- Add new features
- Improve functionality
- Share feedback

## 📄 License

Open source - Free to use and modify for educational purposes.

## 📞 Support

For issues or questions:
1. Check [Troubleshooting](#-troubleshooting) section
2. Review [DEPLOYMENT.md](DEPLOYMENT.md)
3. Check [Streamlit Docs](https://docs.streamlit.io)

---

**Created**: March 2024
**Version**: 1.0.0
**Status**: ✅ Ready to Deploy

Enjoy your college cultural event website! 🎉
