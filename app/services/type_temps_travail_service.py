from sqlalchemy.orm import Session
from app.models.type_temps_travail import TypeTempsTravail

def get_all(db: Session):
    return db.query(TypeTempsTravail).all()

def get_one(db: Session, id: int):
    return db.query(TypeTempsTravail).filter(TypeTempsTravail.id == id).first()

def create(db: Session, data):
    obj = TypeTempsTravail(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def update(db: Session, id: int, data):
    obj = get_one(db, id)
    if obj:
        obj.nom_fr = data.nom_fr
        obj.nom_ar = data.nom_ar
        db.commit()
        db.refresh(obj)
    return obj

def delete(db: Session, id: int):
    obj = get_one(db, id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj