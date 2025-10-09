
# schemas.py
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel,EmailStr

#generate lincense 
class LicenseGenerateRequest(BaseModel):
    product_id: str
    product: str
    features: List[str]
    expiration_days: int
    license_type: str
    version: str  
    product_codes: Optional[List[str]] = None
    user_id: Optional[int] = None


# ... your existing schemas ...

class LicenseUpdateRequest(BaseModel):
    product_id: Optional[str] = None
    product: Optional[str] = None
    features: Optional[List[str]] = None
    expiration_days: Optional[int] = None
    license_type: Optional[str] = None
    version: Optional[str] = None
    product_codes: Optional[List[str]] = None
    #regenerate_token: Optional[bool] = False  # if you want to make a new token


# ✅ get list of linces
class LicenseResponse(BaseModel):
    id: int
    product_id: str
    product: str
    features: Optional[List[str]]
    product_codes: Optional[List[str]]
    expiration_days: int
    license_type: str
    version: Optional[str]
    license_token: str
    expiration_date: Optional[datetime]
    created_at: datetime

    class Config:
        orm_mode = True  # important so Pydantic can read from SQLAlchemy ORM objects


# =========== User Schemas ===========
class UserCreateRequest(BaseModel):
    name: str
    username: str
    email: EmailStr
    mobile_number: str
    password: str  # plain text (will be hashed before saving)

class UserResponse(BaseModel):
    id: int
    name: str
    username: str
    email: EmailStr
    mobile_number: str
    created_at: datetime

    class Config:
        orm_mode = True


class UserUpdateRequest(BaseModel):
    name: Optional[str] = None
    username: Optional[str] = None
    email: Optional[str] = None
    mobile_number: Optional[str] = None
    password: Optional[str] = None



#=============================== Admin Login =========================

class AdminLoginRequest(BaseModel):
    login_id: str
    password: str