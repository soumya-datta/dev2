from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.donor import Donor

router = APIRouter(prefix="/donors", tags=["Donors"])

@router.post("/")
def create_donor(name: str, blood_type: str, location: str, contact: str, db: Session = Depends(get_db)):
    donor = Donor(name=name, blood_type=blood_type, location=location, contact=contact)
    db.add(donor)
    db.commit()
    db.refresh(donor)
    return donor

@router.put("/{donor_id}")
def update_donor(donor_id: int, available: bool, db: Session = Depends(get_db)):
    donor = db.query(Donor).filter(Donor.id == donor_id).first()
    if donor:
        donor.available = available
        db.commit()
        return {"message": "Donor updated"}
    return {"error": "Donor not found"}
