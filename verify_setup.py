import sys
import os

print("Verifying su3_mart setup...")

try:
    from app.database import Base, engine
    from app.models import User, Product
    print("[OK] Imports successful")
except ImportError as e:
    print(f"[ERROR] Import failed: {e}")
    print("Ensure you have installed dependencies: pip install -r requirements.txt")
    sys.exit(1)

try:
    print("Attempting to create database tables...")
    Base.metadata.create_all(bind=engine)
    if os.path.exists("su3_mart.db"):
        print("[OK] Database file 'su3_mart.db' created successfully (or already exists)")
    else: # Should not happen with SQLite
         print("[WARNING] 'su3_mart.db' file not found (check DATABASE_URL if not using sqlite)")
except Exception as e:
    print(f"[ERROR] Database creation failed: {e}")
    sys.exit(1)

print("\nVerification complete! You can run the app using:")
print("uvicorn app.main:app --reload")
