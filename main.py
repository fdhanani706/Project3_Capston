
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import crud, models

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/patients")
def create_patient(name:str, email:str, db:Session=Depends(get_db)):
    return crud.create_patient(db, name, email)

@app.get("/patients")
def read_patients(db:Session=Depends(get_db)):
    return crud.get_patients(db)

@app.post("/vitals")
def add_vitals(patient_id:int, heart_rate:int, db:Session=Depends(get_db)):
    return crud.create_vitals(db, patient_id, heart_rate)
