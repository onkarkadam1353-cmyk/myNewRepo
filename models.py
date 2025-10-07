
from sqlalchemy import Column, Integer, String, Float, JSON, Text, DateTime
from db import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, JSON, Text, DateTime

class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(String, index=True, nullable=False)
    product = Column(String, nullable=False)
    features = Column(JSON, nullable=True)
    product_codes = Column(JSON, nullable=True)                                    #here is we add new line
    expiration_days = Column(Integer, nullable=False)  # already exists
    license_type = Column(String, nullable=False)
    version = Column(String, nullable=True)
    license_token = Column(Text, nullable=False)
        # ✅ NEW COLUMN
    expiration_date = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.now())
