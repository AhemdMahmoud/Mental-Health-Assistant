"""
Sample data initialization script for the Mental Health Assistant application.
This script populates the database with sample data for testing and demonstration.
"""

from backend.app.database.database import SessionLocal, engine
from backend.app.models.models import Base, User, AdviceLibrary, UserSettings
from backend.app.utils.security import hash_password
from datetime import datetime

def init_sample_data():
    """Initialize database with sample data"""
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Clear existing data (optional - comment out to preserve data)
        # db.query(User).delete()
        # db.query(AdviceLibrary).delete()
        # db.commit()
        
        # Create sample users
        sample_patients = [
            User(
                username="patient1",
                email="patient1@example.com",
                password_hash=hash_password("password123"),
                role="patient"
            ),
            User(
                username="patient2",
                email="patient2@example.com",
                password_hash=hash_password("password123"),
                role="patient"
            ),
        ]
        
        sample_doctors = [
            User(
                username="doctor1",
                email="doctor1@example.com",
                password_hash=hash_password("password123"),
                role="doctor"
            ),
        ]
        
        # Add users to session
        for patient in sample_patients:
            db.add(patient)
        for doctor in sample_doctors:
            db.add(doctor)
        
        db.commit()
        
        # Create default settings for patients
        for patient in sample_patients:
            settings = UserSettings(
                user_id=patient.user_id,
                email_notifications=True,
                notification_frequency="daily",
                notification_time="09:00"
            )
            db.add(settings)
        
        db.commit()
        
        # Create advice library entries
        advice_entries = [
            # Stress Management
            AdviceLibrary(
                category="Stress Management",
                title="Progressive Muscle Relaxation",
                content="""
                1. Find a quiet, comfortable place to sit or lie down
                2. Start with your toes - tense them for 5 seconds, then relax
                3. Move up through your body (calves, thighs, stomach, chest, arms, neck, face)
                4. As you tense each muscle group, notice the sensation
                5. When you relax, notice the difference
                6. Take slow, deep breaths throughout
                
                This technique helps reduce physical tension and promotes relaxation.
                """,
                tags="stress,relaxation,muscle"
            ),
            AdviceLibrary(
                category="Stress Management",
                title="5-4-3-2-1 Grounding Technique",
                content="""
                When feeling overwhelmed, use your senses to ground yourself:
                1. Name 5 things you can see
                2. Name 4 things you can touch
                3. Name 3 things you can hear
                4. Name 2 things you can smell
                5. Name 1 thing you can taste
                
                This technique helps bring your attention to the present moment.
                """,
                tags="stress,grounding,mindfulness"
            ),
            
            # Sleep Hygiene
            AdviceLibrary(
                category="Sleep Hygiene",
                title="Tips for Better Sleep",
                content="""
                1. Maintain a consistent sleep schedule (same bedtime and wake time)
                2. Create a dark, cool, quiet sleeping environment
                3. Avoid screens 1 hour before bedtime (blue light disrupts sleep)
                4. Limit caffeine intake, especially in the afternoon
                5. Avoid large meals close to bedtime
                6. Exercise regularly, but not too close to bedtime
                7. Try relaxation techniques before sleep
                8. Keep your bedroom for sleep and intimacy only
                """,
                tags="sleep,hygiene,rest"
            ),
            AdviceLibrary(
                category="Sleep Hygiene",
                title="The 4-7-8 Breathing for Sleep",
                content="""
                This technique can help you fall asleep faster:
                1. Breathe in through your nose for a count of 4
                2. Hold your breath for a count of 7
                3. Exhale slowly through your mouth for a count of 8
                4. Repeat this cycle 4 times
                
                The extended exhale activates your parasympathetic nervous system, promoting relaxation.
                """,
                tags="sleep,breathing,relaxation"
            ),
            
            # Breathing Exercises
            AdviceLibrary(
                category="Breathing Exercises",
                title="Box Breathing Technique",
                content="""
                A simple technique used by stress management professionals:
                1. Breathe in for a count of 4
                2. Hold for a count of 4
                3. Breathe out for a count of 4
                4. Hold for a count of 4
                5. Repeat 5-10 times
                
                This balanced breathing helps calm your nervous system.
                """,
                tags="breathing,stress,mindfulness"
            ),
            
            # Journaling
            AdviceLibrary(
                category="Journaling",
                title="Stream of Consciousness Journaling",
                content="""
                Free-form writing without judgment:
                1. Set a timer for 10-15 minutes
                2. Write whatever comes to mind without censoring
                3. Don't worry about grammar, spelling, or structure
                4. Let your thoughts flow naturally
                5. This is for your eyes only - be honest
                
                Benefits: Clarity, emotional release, self-discovery.
                """,
                tags="journaling,self-reflection,writing"
            ),
            
            # Relaxation
            AdviceLibrary(
                category="Relaxation",
                title="Guided Body Scan Meditation",
                content="""
                A mindfulness practice for relaxation:
                1. Lie down or sit comfortably
                2. Close your eyes and take slow, deep breaths
                3. Focus your attention on the top of your head
                4. Mentally scan down through your body, noticing any sensations
                5. Don't try to change anything, just observe
                6. Continue this scan down to your toes
                7. Finally, notice your whole body as one unified field
                
                Duration: 10-20 minutes. Practice regularly for best results.
                """,
                tags="meditation,relaxation,mindfulness"
            ),
        ]
        
        for advice in advice_entries:
            db.add(advice)
        
        db.commit()
        
        print("✅ Sample data initialized successfully!")
        print(f"Created {len(sample_patients)} sample patients")
        print(f"Created {len(sample_doctors)} sample doctors")
        print(f"Created {len(advice_entries)} advice library entries")
        print("\nSample login credentials:")
        print("  Patient: patient1 / password123")
        print("  Doctor: doctor1 / password123")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error initializing sample data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_sample_data()
