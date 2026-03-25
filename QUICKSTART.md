# ⚡ Quick Start Guide - College Cultural Event Webpage

Get your college cultural event webpage running in **3 minutes**!

## 🎯 Option 1: Direct Launch (Fastest)

### Windows
1. **Double-click** `run_app.bat`
2. Wait for setup to complete
3. Browser opens automatically at `http://localhost:8501`

### macOS/Linux
1. Open Terminal in this folder
2. Run: `bash run_app.sh`
3. Browser opens automatically at `http://localhost:8501`

---

## 🎯 Option 2: Manual Setup

### Step 1: Install Python Dependencies
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Requirements
```bash
pip install -r requirements.txt
```

### Step 3: Run the App
```bash
streamlit run app.py
```

### Step 4: Open in Browser
Navigate to: **http://localhost:8501**

---

## 📝 Customization Checklist

After running the app, customize it for your college:

### 1. Update Event Details ⭐ IMPORTANT
Edit `app.py` and update `SAMPLE_EVENT_DATA`:

```python
"event_name": "Your College Event Name",
"tagline": "Your Inspiring Tagline",
"date": "DD Month, YYYY",
"venue": "Your Venue Name",
```

### 2. Update Events List
Add/edit events in the `featured_events` array:

```python
{
    "name": "Your Event Name",
    "category": "Performance",  # or "Competition"
    "time": "HH:MM AM/PM - HH:MM AM/PM",
    "description": "Brief description",
    "requirements": "Requirements"
}
```

### 3. Update Contact Information
```python
"coordinator_name": "Your Name",
"email": "your-email@college.edu",
"phone": "+91-XXXXXXXXXX",
```

### 4. Update Colors (Optional)
In the CSS section, change:
```python
--primary-color: #0066cc;      # Main color
--secondary-color: #ff6b6b;    # Accent color
--accent-color: #ffd700;       # Highlight color
```

### 5. Add Your College Logo
```python
st.image("path/to/your/logo.png", width=200)
```

---

## 🌐 Deploy Online (Choose One)

### Option A: Streamlit Cloud (FREE - Recommended) ⭐

**Time: 5 minutes**

1. Push your code to GitHub
2. Go to: https://streamlit.io/cloud
3. Click "New app"
4. Select your repo and `app.py`
5. Click "Deploy"
6. Your site is live! 🎉

**Your URL will be:** `https://username-appname.streamlit.app`

### Option B: Heroku (FREE with limitations)

**Time: 10 minutes**

1. Install Heroku CLI
2. Run in terminal:
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   heroku open
   ```

### Option C: PythonAnywhere (FREE with limitations)

**Time: 10 minutes**

1. Sign up at: https://www.pythonanywhere.com
2. Upload your files
3. Create Web App
4. Configure and deploy

### Option D: AWS/DigitalOcean (PAID but powerful)

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

---

## 📱 Testing on Mobile

### Local Testing
1. Run the app locally
2. Find your computer's IP: 
   - Windows: `ipconfig` (look for IPv4 Address)
   - Mac/Linux: `ifconfig` (look for inet)
3. On mobile, visit: `http://YOUR_IP:8501`

### Testing on iOS/Android
- Streamlit Cloud apps automatically responsive
- Heroku apps automatically responsive
- Test using browser DevTools (F12 → Device Mode)

---

## 🔍 Verify Your Setup

✅ Checklist before going live:

- [ ] App runs without errors locally
- [ ] All event information updated
- [ ] Contact details are correct
- [ ] Mobile view looks good
- [ ] Images display properly
- [ ] Forms work correctly
- [ ] Registration link is valid
- [ ] Social media links are correct
- [ ] No typos in content

---

## 📊 File Overview

| File | Purpose |
|------|---------|
| `app.py` | Main application (customize here!) |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `DEPLOYMENT.md` | Detailed deployment guide |
| `CONTENT_PROMPT.md` | Content generation guidelines |
| `.streamlit/config.toml` | Streamlit configuration |
| `run_app.bat` | Windows starter script |
| `run_app.sh` | macOS/Linux starter script |
| `.env.example` | Environment variables template |

---

## ⚠️ Common Issues & Solutions

### Issue: "Port 8501 already in use"
**Solution:**
```bash
streamlit run app.py --server.port=8502
```

### Issue: "ModuleNotFoundError"
**Solution:**
```bash
pip install -r requirements.txt --force-reinstall
```

### Issue: "App doesn't open automatically"
**Solution:** Manually visit `http://localhost:8501` in browser

### Issue: "Changes not showing"
**Solution:** Clear browser cache (Ctrl+Shift+Dell) and refresh (Ctrl+F5)

---

## 🎓 Learning Resources

- **Streamlit Docs:** https://docs.streamlit.io
- **Python Tutorial:** https://docs.python.org/3/tutorial/
- **CONTENT_PROMPT.md:** Learn how to generate content with AI
- **DEPLOYMENT.md:** Detailed deployment options

---

## 💡 Quick Tips

1. **Save your changes:** Streamlit auto-reloads when you save `app.py`
2. **Test registration link:** Make sure it points to correct form
3. **Backup your code:** Use git or cloud storage
4. **Keep contact updated:** Verify email/phone before going live
5. **Promote your event:** Share your live URL on social media!

---

## 🚀 Next Steps

1. **Customize the content** (5 minutes)
2. **Test locally** (2 minutes)
3. **Deploy to cloud** (5 minutes)
4. **Share your link** with students
5. **Monitor feedback** and make updates

---

## ✨ You're All Set!

Now you have:
- ✅ A professional event website
- ✅ Mobile-responsive design
- ✅ Easy customization
- ✅ Multiple deployment options
- ✅ Professional contact forms

**Start building your event presence today!** 🎉

---

## 📞 Need Help?

1. Check [README.md](README.md) for detailed info
2. See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment issues
3. Visit [Streamlit Docs](https://docs.streamlit.io) for technical issues
4. Search Streamlit Community: https://discuss.streamlit.io

---

**Happy event planning! 🎭🎉**
