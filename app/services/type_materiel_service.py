from sqlalchemy.orm import Session
from app.models.type_materiel import TypeMateriel

def create(db: Session, data):
    obj = TypeMateriel(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_all(db: Session):
    return db.query(TypeMateriel).all()

def update(db: Session, id: int, data):
    obj = db.query(TypeMateriel).filter(TypeMateriel.id == id).first()
    obj.nom_ar = data.nom_ar
    obj.nom_fr = data.nom_fr
    db.commit()
    return obj

def delete(db: Session, id: int):
    obj = db.query(TypeMateriel).filter(TypeMateriel.id == id).first()
    db.delete(obj)
    db.commit()
    return {"message": "deleted"}