import os
from sqlalchemy import create_engine, select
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

def check_users_in_database():
    db = SessionLocal()
    try:
        # Count existing users
        from sqlalchemy import select
        users = db.execute(select(User)).fetchall()
        print(f"Number of users in database: {len(users)}")
        
        for i, (user,) in enumerate(users):
            print(f"User {i+1}: {user.username}")
            
    except Exception as e:
        print(f"Error checking users: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    check_users_in_database()