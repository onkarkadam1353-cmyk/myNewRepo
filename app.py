from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db import Base, engine, get_db
from models import License, User,Admin
from typing import List
from schemas import LicenseGenerateRequest, LicenseResponse,UserCreateRequest, UserResponse,AdminLoginRequest,UserUpdateRequest
from utils_auth import hash_password
# =================== License Generation ===================
from datetime import datetime, timedelta
from schemas import LicenseGenerateRequest
from utils_jwt import create_license_token

from fastapi import HTTPException
from schemas import LicenseUpdateRequest, LicenseResponse
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/admin/generate-license")
def generate_license_api(request: LicenseGenerateRequest, db: Session = Depends(get_db)):
    """
    Generate a license for an existing user.
    If user_id is provided, the user must exist.
    """
    # Validate user_id
    if request.user_id is None:
        raise HTTPException(status_code=400, detail="user_id is required to generate a license")

    user = db.query(User).filter(User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Generate license token
    token = create_license_token(
        {
            "product_id": request.product_id,
            "product": request.product,
            "features": request.features,
            "expiration_days": request.expiration_days,
            "license_type": request.license_type,
            "version": request.version,
            "product_codes": request.product_codes,
            "user_id": request.user_id
        },
        expires_delta=request.expiration_days,
    )

    # Calculate expiration date
    expiration_date = datetime.now() + timedelta(days=request.expiration_days)

    # Save license in DB
    new_license = License(
        product_id=request.product_id,
        product=request.product,
        features=request.features,
        expiration_days=request.expiration_days,
        license_type=request.license_type,
        version=request.version,
        license_token=token,
        expiration_date=expiration_date,
        product_codes=request.product_codes,
        user_id=request.user_id
    )

    db.add(new_license)
    db.commit()
    db.refresh(new_license)

    return {
        "status": "ok",
        "license_token": token,
        "features": request.features,
        "user_id": request.user_id,
        "expires_in_days": request.expiration_days
    }

#this api for update lincese
@app.put("/admin/license/{license_id}", response_model=LicenseResponse)
def update_license(license_id: int, request: LicenseUpdateRequest, db: Session = Depends(get_db)):
    """Update a license. Pass regenerate_token=true to make a new token."""
    lic = db.query(License).filter(License.id == license_id).first()
    if not lic:
        raise HTTPException(status_code=404, detail="License not found")

    # update fields only if provided
    if request.product_id is not None:
        lic.product_id = request.product_id
    if request.product is not None:
        lic.product = request.product
    if request.features is not None:
        lic.features = request.features
    if request.expiration_days is not None:
        lic.expiration_days = request.expiration_days
        # also recalculate expiration_date
        from datetime import datetime, timedelta
        lic.expiration_date = datetime.utcnow() + timedelta(days=request.expiration_days)
    if request.license_type is not None:
        lic.license_type = request.license_type
    if request.version is not None:
        lic.version = request.version
    if request.product_codes is not None:
        lic.product_codes = request.product_codes

    # # optionally regenerate token
    # if request.regenerate_token:
    #     from utils_jwt import create_license_token
    #     data = {
    #         "product_id": lic.product_id,
    #         "product": lic.product,
    #         "features": lic.features,
    #         "expiration_days": lic.expiration_days,
    #         "license_type": lic.license_type,
    #         "version": lic.version,
    #         "product_codes": lic.product_codes,
    #     }
    #     lic.license_token = create_license_token(data, expires_delta=lic.expiration_days)

    db.commit()
    db.refresh(lic)
    return lic







#this api for update linces
@app.delete("/admin/license/{license_id}")
def delete_license(license_id: int, db: Session = Depends(get_db)):
    """Delete a license by ID."""
    lic = db.query(License).filter(License.id == license_id).first()
    if not lic:
        raise HTTPException(status_code=404, detail="License not found")

    db.delete(lic)
    db.commit()
    return {"status": "ok", "message": f"License {license_id} deleted"}



#api for get lincense list

@app.get("/admin/licenses", response_model=List[LicenseResponse])
def get_all_licenses(db: Session = Depends(get_db)):
    """Return all licenses stored in DB."""
    licenses = db.query(License).all()
    return licenses

#============================================================= user api ===========================
@app.post("/admin/users", response_model=UserResponse)
def create_user(request: UserCreateRequest, db: Session = Depends(get_db)):
    """Admin creates a new user."""
    # check duplicate username/email
    existing_user = db.query(User).filter(
        (User.username == request.username) | (User.email == request.email)
    ).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username or email already exists")

    new_user = User(
        name=request.name,
        username=request.username,
        email=request.email,
        mobile_number=request.mobile_number,
        password_hash=hash_password(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get("/admin/users", response_model=List[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    """List all users."""
    return db.query(User).all()

# ------------------ UPDATE USER ------------------

@app.put("/admin/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, request: UserUpdateRequest, db: Session = Depends(get_db)):
    """Admin updates a user's details."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Update fields only if provided
    if request.name is not None:
        user.name = request.name
    if request.username is not None:
        user.username = request.username
    if request.email is not None:
        user.email = request.email
    if request.mobile_number is not None:
        user.mobile_number = request.mobile_number
    if request.password is not None:
        user.password_hash = hash_password(request.password)

    db.commit()
    db.refresh(user)
    return user



# ------------------ DELETE USER ------------------

@app.delete("/admin/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):  
    """Admin deletes a user."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"status": "ok", "message": f"User {user.username} deleted successfully"}
#=================================================== Admin Login ===============================================

@app.post("/admin/login")
def admin_login(request: AdminLoginRequest, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.login_id == request.login_id,
                                   Admin.password == request.password).first()
    if not admin:
        raise HTTPException(status_code=401, detail="Invalid login ID or password")
    return {"status": "ok", "message": "Login successful"}


