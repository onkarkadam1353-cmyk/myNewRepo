from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db import Base, engine, get_db
from models import License
from typing import List
from schemas import LicenseGenerateRequest, LicenseResponse
# =================== License Generation ===================
from datetime import datetime, timedelta
from schemas import LicenseGenerateRequest
from utils_jwt import create_license_token

from fastapi import HTTPException
from schemas import LicenseUpdateRequest, LicenseResponse
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI()

#this is api for genereate linces
@app.post("/admin/generate-license")
def generate_license_api(request: LicenseGenerateRequest, db: Session = Depends(get_db)):
    # 1. Generate JWT token
    token = create_license_token(
        {
            "product_id": request.product_id,
            "product": request.product,
            "features": request.features,
            "expiration_days": request.expiration_days,
            "license_type": request.license_type,
            "version": request.version,
            "product_codes": request.product_codes      #   here we add new line
        },
        expires_delta=request.expiration_days,
    )

  
    # 3. Calculate expiration_date
    expiration_date = datetime.now() + timedelta(days=request.expiration_days)

    # 4. Save in DB with all required fields
    new_license = License(
        product_id=request.product_id,
        product=request.product,
        features=request.features,
        expiration_days=request.expiration_days,
        license_type=request.license_type,
        version=request.version,
        license_token=token,          # store JWT here
        expiration_date=expiration_date,
        product_codes=request.product_codes,  #====>  we add line here 
    )

    db.add(new_license)
    db.commit()
    db.refresh(new_license)

    # 5. Return JSON response
    return {
        "status": "ok",
        "license_token": token,
        "features": request.features,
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
