
import os
import time
import jwt  # PyJWT
from datetime import datetime, timedelta


SECRET_KEY = "super-secret-key"
ALGORITHM = "HS256"


class LicenseError(Exception):
    pass

def encode_license(data: dict) -> str:
    """Generate JWT license token"""
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


#======================================== generate api for generate lincens ==============================



def create_license_token(data: dict, expires_delta: int = None):
    """Generate a signed JWT license token"""
    to_encode = data.copy()
    expire = datetime.now() + timedelta(days=expires_delta or 1)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

