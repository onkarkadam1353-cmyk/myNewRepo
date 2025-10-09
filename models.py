from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, JSON, Text, DateTime, ForeignKey
from db import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, JSON, Text, DateTime

class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(String, index=True, nullable=False)
    product = Column(String, nullable=False)
    features = Column(JSON, nullable=True)
    product_codes = Column(JSON, nullable=True)                                    
    expiration_days = Column(Integer, nullable=False)  # already exists
    license_type = Column(String, nullable=False)
    version = Column(String, nullable=True)
    license_token = Column(Text, nullable=False)
    expiration_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.now())
    # new foreign key
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    user = relationship("User", back_populates="licenses")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    mobile_number = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    # relationship: One user -> Many licenses
    licenses = relationship("License", back_populates="user")


class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    login_id = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)  # plain text or hashed
    created_at = Column(DateTime, default=datetime.now)


