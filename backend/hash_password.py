from passlib.context import CryptContext

# Initialize the password context (same as in your auth.py)
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password_for_db(plain_password):
    """
    Hash a password using the same method as your application
    """
    return pwd_context.hash(plain_password[:72])  # Only hash first 72 characters

# Example usage:
if __name__ == "__main__":
    # Example: Hash a password
    password_to_hash = input("Enter the password to hash: ")
    hashed_password = hash_password_for_db(password_to_hash)
    
    print(f"\nPlain password: {password_to_hash}")
    print(f"Hashed password: {hashed_password}")
    
    print(f"\nTo manually insert a user in your Neon DB, use:")
    print(f"INSERT INTO users (username, hashed_password) VALUES ('your_username', '{hashed_password}');")
    
    # Verify the hash works
    def verify_password(plain, hashed):
        return pwd_context.verify(plain[:72], hashed)
    
    is_valid = verify_password(password_to_hash, hashed_password)
    print(f"\nVerification test: {is_valid} (should be True)")