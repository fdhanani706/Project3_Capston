
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import models

engine = create_engine("sqlite:///:memory:")
Session = sessionmaker(bind=engine)
models.Base.metadata.create_all(engine)

def test_patient_creation():
    db = Session()
    p = models.Patient(name="Test", email="test@test.com")
    db.add(p)
    db.commit()
    assert p.id is not None
