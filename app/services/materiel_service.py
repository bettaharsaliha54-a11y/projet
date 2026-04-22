from sqlalchemy.orm import Session
from app.models.materiel import Materiel

def create(db: Session, data):
    obj = Materiel(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db: Session):
    return db.query(Materiel).all()

def update(db: Session, recensement_id, type_materiel_id, data):
    obj = db.query(Materiel).filter(
        Materiel.recensement_id == recensement_id,
        Materiel.type_materiel_id == type_materiel_id
    ).first()

    obj.nombre = data.nombre
    db.commit()
    return obj

def delete(db: Session, recensement_id, type_materiel_id):
    obj = db.query(Materiel).filter(
        Materiel.recensement_id == recensement_id,
        Materiel.type_materiel_id == type_materiel_id
    ).first()

    db.delete(obj)
    db.commit()
    return {"message": "deleted"}