import os
from database import DATABASE_URL

print("Current DATABASE_URL in your app:")
print(DATABASE_URL)

# Check if it's using PostgreSQL (Neon) or SQLite
if DATABASE_URL.startswith("postgresql"):
    print("\nYour app is configured to use PostgreSQL (Neon database)")
elif DATABASE_URL.startswith("sqlite"):
    print("\nYour app is configured to use SQLite, not Neon database")
else:
    print(f"\n? Unknown database type: {DATABASE_URL}")