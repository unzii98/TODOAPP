from sqlalchemy.orm import sessionmaker
from database import engine
from models import User
from auth import get_password_hash

# Create a fresh session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

try:
    # Check if the user already exists
    existing_user = db.query(User).filter(User.username == "testuser123450").first()
    
    if existing_user:
        print(f"User 'testuser123450' already exists in database")
    else:
        print("User 'testuser123450' does not exist in database")
        
        # Let's create the user directly in the database to test
        new_user = User(
            username="testuser123450",
            hashed_password=get_password_hash("123450")
        )
        db.add(new_user)
        db.commit()
        print("Added user 'testuser123450' directly to database")
        
        # Verify the user was added
        added_user = db.query(User).filter(User.username == "testuser123450").first()
        if added_user:
            print(f"Verified: User 'testuser123450' exists in database with ID: {added_user.id}")
        else:
            print("ERROR: User was not added to database")

    # Count all users
    all_users = db.query(User).all()
    print(f"Total users in database: {len(all_users)}")
    for user in all_users:
        print(f"  - {user.username} (ID: {user.id})")

finally:
    db.close()