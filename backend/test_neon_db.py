import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get the database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")
print(f"Database URL: {DATABASE_URL}")

# Check if it contains the problematic quotes
if DATABASE_URL.startswith("'") and DATABASE_URL.endswith("'"):
    print("ERROR: Database URL has quotes around it!")
    DATABASE_URL = DATABASE_URL.strip("'\"")
    print(f"Cleaned Database URL: {DATABASE_URL}")

# Create engine
try:
    engine = create_engine(DATABASE_URL)
    print("Engine created successfully")
    
    # Test the connection
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Neon DB connection successful!")
        print(result.fetchone())
        
except Exception as e:
    print(f"Error connecting to Neon DB: {e}")