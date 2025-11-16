# Quick Start Guide - Mental Health Assistant

## 🚀 5-Minute Setup

### Step 1: Initial Setup (Windows)
```bash
# Navigate to the project directory
cd c:\Users\11\Downloads\abonaser\mental_health_assistant

# Run the setup script
setup.bat
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Create a `.env` configuration file
- Initialize the database with sample data

### Step 2: Start the Backend API (Terminal 1)
```bash
# Activate virtual environment (if not already active)
venv\Scripts\activate

# Start the backend server
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
Uvicorn running on http://0.0.0.0:8000
```

**Access API docs:** http://localhost:8000/docs

### Step 3: Start the Frontend (Terminal 2)
```bash
# Activate virtual environment
venv\Scripts\activate

# Start the Streamlit app
streamlit run frontend/app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 🔑 Test Credentials

After running setup, use these credentials:

**Patient Account:**
- Username: `patient1`
- Password: `password123`

**Doctor Account:**
- Username: `doctor1`
- Password: `password123`

## 📋 First Time Using the App

### As a Patient:
1. Login with patient1 / password123
2. Go to "Daily Check-in" tab
3. Fill in your mood, stress level, sleep hours, and quality
4. Click "Save Today's Check-in"
5. View your data in "My Data & Trends" section
6. Browse wellness tips in "Advice Library"

### As a Doctor:
1. Login with doctor1 / password123
2. View the dashboard (under development)
3. Access patient data once features are complete

## 🛠️ Project Structure

```
mental_health_assistant/
├── backend/           # FastAPI backend
│   └── app/
│       ├── main.py               # Main application
│       ├── models/               # Database models
│       ├── routes/               # API endpoints
│       ├── database/             # Database setup
│       └── utils/                # Utilities
├── frontend/          # Streamlit frontend
│   ├── app.py                    # Main app
│   └── pages/                    # App pages
├── data/              # SQLite database (created at runtime)
├── tests/             # Test files
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variables template
└── README.md          # Full documentation
```

## 🔧 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'backend'"

**Solution:**
1. Make sure you're in the correct directory: `c:\Users\11\Downloads\abonaser\mental_health_assistant`
2. Ensure virtual environment is activated
3. Run `pip install -r requirements.txt`

### Issue: Port 8000 already in use

**Solution:** Use a different port:
```bash
python -m uvicorn backend.app.main:app --reload --port 8001
```

Then update the API URL in `frontend/app.py` to `http://localhost:8001`

### Issue: Streamlit not found

**Solution:**
```bash
pip install streamlit plotly pandas
```

### Issue: "Permission denied" when running setup.bat

**Solution:** Run Command Prompt as Administrator, then run `setup.bat`

## 📚 API Documentation

Once the backend is running, access the interactive API documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 📝 Next Steps

1. **Explore the API:**
   - Try endpoints in the Swagger UI
   - Create daily logs via the API
   - View patient data (as doctor)

2. **Test the Frontend:**
   - Complete daily check-ins
   - View trends and analytics
   - Explore wellness resources

3. **Customize:**
   - Edit `.env` for your settings
   - Add more advice entries to the database
   - Customize email notifications

## 🔐 Security Note

The default `SECRET_KEY` in `.env` is for development only. For production:

1. Edit `.env` and generate a strong `SECRET_KEY`
2. Enable HTTPS/SSL
3. Set proper `CORS` origins
4. Use environment-specific secrets management

## 📞 Support

If you encounter issues:

1. Check the README.md for comprehensive documentation
2. Review error messages carefully
3. Ensure all dependencies are installed: `pip install -r requirements.txt`
4. Check if both backend and frontend are running

## ✨ Features Available Now

✅ User authentication (register/login)
✅ Daily mood tracking form
✅ Streamlit UI framework
✅ Database setup and models
✅ Basic dashboard layout
✅ Advice library (backend ready)
✅ Test data initialized

🔄 Coming Soon:
- Advanced visualizations
- Doctor dashboard
- Email notifications
- PDF/Excel exports
- Rule-based chatbot

---

**Enjoy using Mental Health Assistant! Remember: This tool is here to support your wellness journey, not replace professional care.** 🧠💚
