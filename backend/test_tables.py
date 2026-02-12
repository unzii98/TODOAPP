import os
from sqlalchemy import create_engine, inspect
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get the database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")
print(f"Database URL: {DATABASE_URL}")

# Import your models and database setup
from database import engine, Base
from models import User, Todo

# Check if tables exist
inspector = inspect(engine)
tables = inspector.get_table_names()
print(f"Existing tables: {tables}")

# Create tables if they don't exist
print("Creating tables if they don't exist...")
Base.metadata.create_all(bind=engine)

# Check again
inspector = inspect(engine)
tables = inspector.get_table_names()
print(f"Tables after creation: {tables}")

# Test inserting and retrieving a user
from sqlalchemy.orm import sessionmaker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

try:
    # Count existing users
    from sqlalchemy import select
    user_count = db.execute(select(User)).fetchall()
    print(f"Number of existing users: {len(user_count)}")
    
    # Try to create a test user
    from auth import get_password_hash
    test_user = User(username="testuser", hashed_password=get_password_hash("testpassword"))
    
    # Check if user already exists
    existing_user_result = db.execute(select(User).where(User.username == "testuser"))
    existing_user = existing_user_result.first()
    if not existing_user:
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        print("Test user created successfully")
    else:
        print("Test user already exists")
        
finally:
    db.close()