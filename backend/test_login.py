import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from database import Base
from models import User
from auth import get_password_hash, verify_password
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Use the same database configuration as in your app
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def test_login_process():
    print("Testing login process...")
    
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    
    # Create a test user directly in the database
    db = SessionLocal()
    try:
        # Check if test user already exists
        existing_user_result = db.execute(select(User).where(User.username == "testuser"))
        existing_user = existing_user_result.first()
        
        if existing_user:
            print("Test user already exists, using existing user")
            test_user = existing_user[0]  # Get the User object from the tuple
        else:
            # Create a new test user
            hashed_password = get_password_hash("testpassword")
            test_user = User(username="testuser", hashed_password=hashed_password)
            db.add(test_user)
            db.commit()
            db.refresh(test_user)
            print("Created test user")
        
        print(f"Username: {test_user.username}")
        print(f"Hashed password in DB: {test_user.hashed_password[:50]}...")  # Show first 50 chars
        
        # Test password verification
        is_valid = verify_password("testpassword", test_user.hashed_password)
        print(f"Password verification (correct password): {is_valid}")
        
        is_invalid = verify_password("wrongpassword", test_user.hashed_password)
        print(f"Password verification (wrong password): {is_invalid}")
        
        # Test with a password longer than 72 characters (since your code uses password[:72])
        long_password = "a" * 80  # 80 character password
        long_hashed = get_password_hash(long_password)
        print(f"Long password hash: {long_hashed[:50]}...")  # Show first 50 chars
        
        # Verify the long password
        long_is_valid = verify_password(long_password, long_hashed)
        print(f"Long password verification: {long_is_valid}")
        
        # Test with a password that differs after 72 characters
        long_password2 = "a" * 72 + "different_suffix"
        long_is_valid2 = verify_password(long_password2, long_hashed)
        print(f"Long password with different suffix verification: {long_is_valid2}")
        
    except Exception as e:
        print(f"Error during login test: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_login_process()