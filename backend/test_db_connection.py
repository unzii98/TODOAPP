import os
from sqlalchemy import create_engine, select, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Use the same database configuration as in your app
DATABASE_URL = os.getenv("DATABASE_URL")
print(f"Current DATABASE_URL: {DATABASE_URL}")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

from models import User

def check_users_and_test_connection():
    db = SessionLocal()
    try:
        # Test basic connection
        result = db.execute(text("SELECT version()")).fetchone()
        print(f"Database version info: {result[0][:50]}...")
        
        # Count existing users
        from sqlalchemy import select
        users = db.execute(select(User)).fetchall()
        print(f"Number of users in database: {len(users)}")
        
        for i, (user,) in enumerate(users):
            print(f"User {i+1}: {user.username}")
        
        # Let's also try to manually insert a test user to see if it persists
        print("\nTrying to insert a test user...")
        from auth import get_password_hash
        test_user = User(username="connection_test", hashed_password=get_password_hash("test_password"))
        db.add(test_user)
        db.commit()
        print("Test user inserted successfully")
        
        # Check if the test user appears
        users_after_insert = db.execute(select(User)).fetchall()
        print(f"Number of users after insert: {len(users_after_insert)}")
        
    except Exception as e:
        print(f"Error checking users: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    check_users_and_test_connection()