from sqlalchemy.orm import Session
from app.models.type_batiment import TypeBatiment
from app.schemas.type_batiment import TypeBatimentCreate


# ✅ CREATE
def create_type(db: Session, data: TypeBatimentCreate):
    new_type = TypeBatiment(
        nom_fr=data.nom_fr,
        nom_ar=data.nom_ar
    )
    db.add(new_type)
    db.commit()
    db.refresh(new_type)
    return new_type


# ✅ GET ALL
def get_all_types(db: Session):
    return db.query(TypeBatiment).all()


# ✅ GET ONE
def get_type(db: Session, id: int):
    return db.query(TypeBatiment).filter(TypeBatiment.id == id).first()


# ✅ UPDATE
def update_type(db: Session, id: int, data: TypeBatimentCreate):
    obj = db.query(TypeBatiment).filter(TypeBatiment.id == id).first()

    if not obj:
        return None

    obj.nom_fr = data.nom_fr
    obj.nom_ar = data.nom_ar

    db.commit()
    db.refresh(obj)
    return obj


# ✅ DELETE
def delete_type(db: Session, id: int):
    obj = db.query(TypeBatiment).filter(TypeBatiment.id == id).first()

    if not obj:
        return None

    db.delete(obj)
    db.commit()
    return obj