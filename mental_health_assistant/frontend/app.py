import streamlit as st
import requests
import json
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Mental Health Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for calming design
st.markdown("""
    <style>
    .main {
        padding: 2rem;
        background-color: #f5f9ff;
    }
    .stButton>button {
        background-color: #2E86AB;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
        font-weight: 500;
    }
    .stButton>button:hover {
        background-color: #1B5087;
    }
    h1, h2, h3 {
        color: #1B5087;
        font-weight: 600;
    }
    .header-text {
        color: #2E86AB;
        font-size: 24px;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# API base URL
API_URL = "http://localhost:8000/api"

# Session state management
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.token = None
    st.session_state.user = None

def register_user(username: str, email: str, password: str, role: str):
    """Register a new user"""
    try:
        response = requests.post(
            f"{API_URL}/auth/register",
            json={
                "username": username,
                "email": email,
                "password": password,
                "role": role
            }
        )
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json().get("detail", "Registration failed")
    except Exception as e:
        return False, str(e)

def login_user(username: str, password: str):
    """Login user and get JWT token"""
    try:
        response = requests.post(
            f"{API_URL}/auth/login",
            json={"username": username, "password": password}
        )
        if response.status_code == 200:
            data = response.json()
            st.session_state.token = data["access_token"]
            st.session_state.user = data["user"]
            st.session_state.authenticated = True
            return True, "Login successful"
        else:
            return False, response.json().get("detail", "Login failed")
    except Exception as e:
        return False, str(e)

def logout_user():
    """Logout user"""
    st.session_state.authenticated = False
    st.session_state.token = None
    st.session_state.user = None

# Main App Logic
if not st.session_state.authenticated:
    # Show login/register page
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="header-text">🧠 Mental Health Assistant</div>', unsafe_allow_html=True)
        st.markdown("Your personal mental wellness tracking companion")
    
    with col2:
        st.markdown("")  # Empty for spacing
    
    st.divider()
    
    # Tab selection
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login to Your Account")
        
        login_username = st.text_input("Username", key="login_username")
        login_password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", use_container_width=True):
            if login_username and login_password:
                success, message = login_user(login_username, login_password)
                if success:
                    st.success("Login successful! 🎉")
                    st.rerun()
                else:
                    st.error(f"Login failed: {message}")
            else:
                st.warning("Please enter username and password")
    
    with tab2:
        st.subheader("Create New Account")
        
        reg_username = st.text_input("Username", key="reg_username")
        reg_email = st.text_input("Email", key="reg_email")
        reg_password = st.text_input("Password", type="password", key="reg_password")
        reg_password_confirm = st.text_input("Confirm Password", type="password", key="reg_password_confirm")
        reg_role = st.selectbox("Account Type", ["patient", "doctor"], key="reg_role")
        
        if st.button("Register", use_container_width=True):
            if reg_username and reg_email and reg_password:
                if reg_password != reg_password_confirm:
                    st.error("Passwords do not match")
                else:
                    success, result = register_user(reg_username, reg_email, reg_password, reg_role)
                    if success:
                        st.success("Registration successful! Please login. 🎉")
                        # Auto-login
                        login_success, _ = login_user(reg_username, reg_password)
                        if login_success:
                            st.rerun()
                    else:
                        st.error(f"Registration failed: {result}")
            else:
                st.warning("Please fill in all fields")
    
    # Emergency resources section
    st.divider()
    st.subheader("⚠️ Emergency Resources")
    st.markdown("""
    If you're in crisis or having thoughts of self-harm, please reach out:
    
    - **National Suicide Prevention Lifeline**: 988 (Call or Text)
    - **Crisis Text Line**: Text HOME to 741741
    - **International Association for Suicide Prevention**: https://www.iasp.info/resources/Crisis_Centres/
    
    This application does NOT replace professional mental health care.
    """)

else:
    # Main authenticated app
    st.sidebar.markdown(f"### Welcome, {st.session_state.user['username']}! 👋")
    st.sidebar.markdown(f"**Role**: {st.session_state.user['role'].capitalize()}")
    st.sidebar.divider()
    
    # Navigation
    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Daily Check-in", "My Data", "Advice Library", "Settings"],
        label_visibility="collapsed"
    )
    
    if st.sidebar.button("Logout", use_container_width=True):
        logout_user()
        st.rerun()
    
    st.sidebar.divider()
    st.sidebar.markdown("""
    ### Emergency Resources
    - **988** - Crisis Lifeline
    - **741741** - Crisis Text Line
    """)
    
    # Display selected page
    if page == "Dashboard":
        st.title(f"👋 Welcome, {st.session_state.user['username']}!")
        st.markdown("### Your Mental Health Dashboard")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Today's Mood", "Not logged", delta="Log in your mood")
        with col2:
            st.metric("This Week's Avg Stress", "--", delta="View trends")
        with col3:
            st.metric("Sleep Quality", "--", delta="Track sleep")
        
        st.divider()
        st.info("👉 Start by logging your daily mood check-in to see your dashboard come alive!")
    
    elif page == "Daily Check-in":
        st.title("📝 Daily Check-in")
        st.markdown("How are you feeling today?")
        
        col1, col2 = st.columns(2)
        
        with col1:
            mood = st.slider("How is your mood? (1-10)", 1, 10, 5, help="1 = Very Bad, 10 = Excellent")
            stress = st.slider("Stress Level (1-10)", 1, 10, 5, help="1 = Very Low, 10 = Very High")
        
        with col2:
            sleep_hours = st.number_input("Hours of Sleep", min_value=0.0, max_value=24.0, step=0.5, value=7.0)
            sleep_quality = st.slider("Sleep Quality (1-5)", 1, 5, 3, help="1 = Poor, 5 = Excellent")
        
        notes = st.text_area("Additional Notes (optional)", placeholder="Share any thoughts or feelings...")
        
        if st.button("Save Today's Check-in", use_container_width=True, type="primary"):
            st.success("✅ Your check-in has been saved!")
            st.balloons()
    
    elif page == "My Data":
        st.title("📊 My Data & Trends")
        st.markdown("Visualize your mental health journey")
        
        time_range = st.selectbox("Time Range", ["Last 7 Days", "Last 30 Days", "Last 3 Months"])
        
        st.info("📈 Your data visualizations will appear here soon!")
    
    elif page == "Advice Library":
        st.title("💡 Wellness Tips & Resources")
        
        category = st.selectbox(
            "Browse by Category",
            ["Stress Management", "Sleep Hygiene", "Breathing Exercises", "Journaling", "Relaxation"]
        )
        
        st.markdown("### Featured Wellness Tips")
        
        tip1 = st.expander("🌬️ 4-7-8 Breathing Technique")
        with tip1:
            st.markdown("""
            1. Breathe in through your nose for a count of 4
            2. Hold your breath for a count of 7
            3. Exhale through your mouth for a count of 8
            4. Repeat 4 times
            
            This technique helps calm your nervous system.
            """)
        
        tip2 = st.expander("📔 Journaling for Mental Clarity")
        with tip2:
            st.markdown("""
            - Write freely without judging yourself
            - Write for 10-15 minutes daily
            - Explore your thoughts and feelings
            - Don't worry about grammar or structure
            """)
    
    elif page == "Settings":
        st.title("⚙️ Settings")
        
        st.subheader("Notification Preferences")
        email_notifications = st.checkbox("Enable email notifications", value=True)
        notification_freq = st.selectbox("Notification Frequency", ["Daily", "Weekly"])
        notification_time = st.time_input("Notification Time", datetime.strptime("09:00", "%H:%M").time())
        
        if st.button("Save Settings", use_container_width=True):
            st.success("✅ Settings saved!")
        
        st.divider()
        st.subheader("Account Information")
        st.markdown(f"**Username**: {st.session_state.user['username']}")
        st.markdown(f"**Email**: {st.session_state.user['email']}")
        st.markdown(f"**Role**: {st.session_state.user['role'].capitalize()}")
