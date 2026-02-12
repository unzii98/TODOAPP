import os
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from models import User

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL')
print(f"Connecting to: {DATABASE_URL}")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

db = SessionLocal()
try:
    users = db.execute(select(User)).fetchall()
    print(f'Total users in database: {len(users)}')
    for i, (user,) in enumerate(users):
        print(f'User {i+1}: {user.username}')
finally:
    db.close()