
# schemas.py
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel

#generate lincense 
class LicenseGenerateRequest(BaseModel):
    product_id: str
    product: str
    features: List[str]
    expiration_days: int
    license_type: str
    version: str  
    product_codes: Optional[List[str]] = None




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

