from sqlalchemy.orm import Session
from app.models.main_oeuvre import MainOeuvre
from app.models.recensement import Recensement


# 🔍 GET ALL
def get_all(db: Session):
    return db.query(MainOeuvre).all()


# 🔍 GET ONE (composite key)
def get_one(db: Session, recensement_id, type_travail_id, sexe_id, type_temps_id):
    return db.query(MainOeuvre).filter_by(
        recensement_id=recensement_id,
        type_travail_id=type_travail_id,
        sexe_id=sexe_id,
        type_temps_id=type_temps_id
    ).first()


# ➕ CREATE
def create(db: Session, data):

    # ✅ 1. تحقق من وجود recensement
    rec = db.query(Recensement).filter(
        Recensement.id == data.recensement_id
    ).first()

    if not rec:
        raise Exception("Recensement not found")

    # ✅ 2. تحقق من عدم التكرار (composite key)
    existing = get_one(
        db,
        data.recensement_id,
        data.type_travail_id,
        data.sexe_id,
        data.type_temps_id
    )

    if existing:
        raise Exception("MainOeuvre already exists")

    # ✅ 3. إنشاء
    obj = MainOeuvre(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)

    return obj


# ✏️ UPDATE (تغيير nb فقط)
def update(db: Session, id: int, data):
 obj = db.query(MainOeuvre).filter(MainOeuvre.id == id).first()
    

 if not obj:
     raise Exception("MainOeuvre not found")
 obj.recensement_id = data.recensement_id
 obj.type_travail_id = data.type_travail_id
 obj.sexe_id = data.sexe_id
 obj.type_temps_id = data.type_temps_id
 obj.nb = data.nb
 db.commit()
 db.refresh(obj)
 return obj



 




# ❌ DELETE
def delete(db: Session, recensement_id, type_travail_id, sexe_id, type_temps_id):

    obj = get_one(db, recensement_id, type_travail_id, sexe_id, type_temps_id)

    if not obj:
        raise Exception("MainOeuvre not found")

    db.delete(obj)
    db.commit()

    return {"message": "Deleted successfully"}