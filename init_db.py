# init_db.py
from db import Base, engine
from models import License, LicenseActivation

print("📌 Creating database tables...")
Base.metadata.create_all(bind=engine)
print("✅ Done.")
