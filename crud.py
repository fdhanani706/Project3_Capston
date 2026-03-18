
from sqlalchemy.orm import Session
import models

def create_patient(db: Session, name: str, email: str):
    patient = models.Patient(name=name, email=email)
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

def get_patients(db: Session):
    return db.query(models.Patient).all()

def create_vitals(db: Session, patient_id: int, heart_rate:int):
    vitals = models.VitalSigns(patient_id=patient_id, heart_rate=heart_rate)
    db.add(vitals)
    db.commit()
    db.refresh(vitals)
    return vitals
