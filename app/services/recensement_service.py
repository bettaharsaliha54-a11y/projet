from sqlalchemy.orm import Session
from app.models.recensement import Recensement

def create(db: Session, data):
    obj = Recensement(nom=data.nom)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db: Session):
    return db.query(Recensement).all()

def get_one(db: Session, id: int):
    return db.query(Recensement).filter(Recensement.id == id).first()

def update(db: Session, id: int, data):
    obj = get_one(db, id)
    obj.nom = data.nom
    db.commit()
    return obj

def delete(db: Session, id: int):
    obj = get_one(db, id)
    db.delete(obj)
    db.commit()
    return {"message": "deleted"}