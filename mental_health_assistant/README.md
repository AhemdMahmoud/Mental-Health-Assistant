# Mental Health Assistant - Daily Mood Tracking System

A comprehensive web-based mental health monitoring application that enables patients to track daily mental health indicators (mood, stress, sleep quality) and provides healthcare professionals with structured data for better diagnosis and treatment planning.

## 🎯 Project Overview

This application provides a secure platform for:
- **Patients**: Daily mental health tracking with visualizations and wellness tips
- **Healthcare Professionals**: Structured patient data access with analysis tools and export capabilities

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database
- **JWT Authentication** - Secure token-based authentication
- **Pydantic** - Data validation using Python type annotations

### Frontend
- **Streamlit** - Python web app framework for rapid UI development
- **Plotly** - Interactive data visualization
- **Pandas** - Data analysis and manipulation

### Additional Libraries
- **python-jose** - JWT implementation
- **passlib + bcrypt** - Password hashing and security
- **APScheduler** - Task scheduling for notifications
- **fpdf2** - PDF generation
- **xlsxwriter** - Excel file generation

## 📋 Database Schema

```
Users (user_id, username, email, password_hash, role, created_at, is_active)
├── DailyLogs (log_id, user_id, date, mood_level, stress_level, sleep_hours, sleep_quality, notes, created_at)
├── UserSettings (setting_id, user_id, email_notifications, notification_frequency, notification_time)
└── DoctorPatients (doctor_patient_id, doctor_id, patient_id, created_at)

AdviceLibrary (advice_id, category, title, content, tags, created_at)
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone/Download the project**
   ```bash
   cd c:\Users\11\Downloads\abonaser\mental_health_assistant
   ```

2. **Create a Python virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create environment file**
   ```bash
   copy .env.example .env
   ```
   
   Edit `.env` and update:
   - `SECRET_KEY` with a secure random string
   - `SMTP_SERVER`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD` for email notifications

6. **Initialize the database**
   ```bash
   python -c "from backend.app.database.database import init_db; init_db()"
   ```

## 📖 Running the Application

### Start the Backend API (Terminal 1)
```bash
cd c:\Users\11\Downloads\abonaser\mental_health_assistant
venv\Scripts\activate
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
- **API Documentation**: `http://localhost:8000/docs`
- **Alternative Docs**: `http://localhost:8000/redoc`

### Start the Frontend App (Terminal 2)
```bash
cd c:\Users\11\Downloads\abonaser\mental_health_assistant
venv\Scripts\activate
streamlit run frontend/app.py
```

The application will open in your browser at `http://localhost:8501`

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user info

### Daily Logs
- `POST /api/daily-logs/` - Create daily log entry
- `GET /api/daily-logs/` - Get user's daily logs
- `GET /api/daily-logs/{log_id}` - Get specific log
- `PUT /api/daily-logs/{log_id}` - Update log entry

### Advice Library
- `GET /api/advice/` - Get all advice entries
- `GET /api/advice/search?query=...` - Search advice
- `GET /api/advice/category/{category}` - Get advice by category

### Doctor Features
- `GET /api/doctor/patients/` - List assigned patients
- `GET /api/doctor/patients/{patient_id}/data` - Get patient data
- `POST /api/doctor/patients/{patient_id}/export/pdf` - Export PDF report
- `POST /api/doctor/patients/{patient_id}/export/excel` - Export Excel report

## 🔐 Security Features

- **JWT Token Authentication** - Secure API endpoints with JWT tokens
- **Password Hashing** - Bcrypt for secure password storage
- **Role-Based Access Control** - Separate patient and doctor access levels
- **SQL Injection Prevention** - Using SQLAlchemy ORM
- **HTTPS Ready** - Designed for deployment with SSL/TLS
- **CORS Configuration** - Controlled cross-origin requests
- **Session Management** - Token-based sessions (no localStorage in Streamlit)

## 👥 User Roles

### Patient
- Register and login
- Daily mood, stress, and sleep tracking
- View personal trends and analytics
- Access wellness advice library
- Chat with supportive bot
- Configure notification preferences
- Export personal data

### Doctor
- Login with doctor credentials
- View assigned patients
- Access patient data and trends
- Perform comparative analysis
- Export patient reports (PDF/Excel)
- Filter and search capabilities
- (Future: Add notes and observations)

## 📊 Features Overview

### Daily Check-in Form
- Mood rating (1-10 scale)
- Stress level (1-10 scale)
- Sleep hours (0-24)
- Sleep quality (1-5 scale)
- Optional notes field
- Date-stamped entries

### Data Visualization
- Mood trends (line/bar charts)
- Stress level progression
- Sleep quality patterns
- Time range filters (7 days, 30 days, 3 months)
- Interactive Plotly charts
- Exportable visualizations

### Wellness Resources
- Organized advice library by category
- Stress management techniques
- Breathing exercises
- Journaling prompts
- Sleep hygiene tips
- Searchable interface

### Notifications
- Welcome email on registration
- Daily reminder emails
- Weekly summary emails
- Customizable notification preferences
- Unsubscribe option

### Data Exports
- PDF reports with charts and formatting
- Excel exports with raw data
- Date range selection
- Professional formatting

## 🧪 Testing

Run unit tests:
```bash
pytest tests/
```

Run with coverage:
```bash
pytest --cov=backend tests/
```

## ⚙️ Environment Variables

```
SECRET_KEY - JWT signing secret (change in production!)
ALGORITHM - JWT algorithm (HS256)
ACCESS_TOKEN_EXPIRE_MINUTES - Token expiration time
DATABASE_URL - SQLite database path
SMTP_SERVER - Email server address
SMTP_PORT - Email server port
SMTP_USERNAME - Email account username
SMTP_PASSWORD - Email account password (use app-specific password for Gmail)
```

## 🚨 Important Disclaimers

**This application is NOT a replacement for professional mental health care.**

- This tool is designed for monitoring and tracking purposes only
- It should not be used for diagnosis or treatment decisions
- Always consult qualified mental health professionals
- In case of crisis, use emergency resources immediately

## 🆘 Emergency Resources

If you're in crisis or having thoughts of self-harm:

- **US - National Suicide Prevention Lifeline**: 988 (Call or Text)
- **Crisis Text Line**: Text HOME to 741741
- **International Association for Suicide Prevention**: https://www.iasp.info/resources/Crisis_Centres/
- **International Helpline**: https://findahelpline.com

## 📝 Project Structure

```
mental_health_assistant/
├── backend/
│   └── app/
│       ├── models/
│       │   ├── models.py (SQLAlchemy models)
│       │   └── schemas.py (Pydantic schemas)
│       ├── routes/
│       │   ├── auth.py
│       │   ├── daily_logs.py
│       │   ├── advice.py
│       │   └── doctor.py
│       ├── database/
│       │   └── database.py (DB connection and init)
│       ├── utils/
│       │   ├── security.py (JWT, hashing)
│       │   ├── email.py (Email notifications)
│       │   ├── export.py (PDF/Excel generation)
│       │   └── chatbot.py (Rule-based bot)
│       └── main.py (FastAPI app)
├── frontend/
│   ├── app.py (Main Streamlit app)
│   ├── pages/
│   │   ├── dashboard.py
│   │   ├── checkin.py
│   │   ├── visualization.py
│   │   ├── advice.py
│   │   └── doctor_dashboard.py
│   └── utils/
│       ├── auth.py
│       └── api.py
├── data/
│   └── mental_health.db (SQLite database - created at runtime)
├── tests/
│   ├── test_auth.py
│   ├── test_daily_logs.py
│   └── test_export.py
├── requirements.txt
├── .env.example
└── README.md
```

## 🔄 Implementation Progress

- ✅ Project structure and setup
- ✅ Database schema and models
- ✅ Authentication system (JWT, registration, login)
- ✅ Basic Streamlit UI framework
- 🔄 Daily tracking feature
- 🔄 Data visualization
- 🔄 Doctor dashboard
- 🔄 Email notifications
- 🔄 Advice library and chatbot
- 🔄 Export functionality
- 🔄 Testing suite

## 📖 Documentation

### For Developers
- API documentation available at `/docs` when backend is running
- Code is well-commented and modular
- Each component has clear separation of concerns

### For Users
- In-app tutorials and guidance
- FAQ section (coming soon)
- User guide with screenshots (coming soon)

## 🤝 Contributing

To contribute to this project:
1. Create a feature branch
2. Make your changes
3. Add tests for new functionality
4. Submit a pull request

## 📄 License

This project is provided as-is for educational purposes.

## 💬 Support

For issues or questions, please reach out or create an issue in the repository.

---

**Remember**: Your mental health is important. This tool is here to help you track and understand your wellness journey, but professional help is always available and encouraged when needed.
