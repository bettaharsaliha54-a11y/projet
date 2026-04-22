from sqlalchemy.orm import Session
from app.models.batiment import Batiment
from app.schemas.batiment import BatimentCreate


# ---------------------------
# CREATE
# ---------------------------
def create_batiment(db: Session, data: BatimentCreate):
    new_batiment = Batiment(**data.dict())
    db.add(new_batiment)
    db.commit()
    db.refresh(new_batiment)
    return new_batiment


# ---------------------------
# GET ALL
# ---------------------------
def get_all_batiments(db: Session):
    return db.query(Batiment).all()


# ---------------------------
# GET ONE
# ---------------------------
def get_batiment(db: Session, batiment_id: int):
    return db.query(Batiment).filter(Batiment.id == batiment_id).first()


# ---------------------------
# UPDATE
# ---------------------------
def update_batiment(db: Session, batiment_id: int, data: BatimentCreate):
    batiment = db.query(Batiment).filter(Batiment.id == batiment_id).first()

    if not batiment:
        return None

    batiment.recensement_id = data.recensement_id
    batiment.type_batiment_id = data.type_batiment_id
    batiment.nombre = data.nombre
    batiment.surface = data.surface

    db.commit()
    db.refresh(batiment)
    return batiment


# ---------------------------
# DELETE
# ---------------------------
def delete_batiment(db: Session, batiment_id: int):
    batiment = db.query(Batiment).filter(Batiment.id == batiment_id).first()

    if not batiment:
        return None

    db.delete(batiment)
    db.commit()
    return batiment