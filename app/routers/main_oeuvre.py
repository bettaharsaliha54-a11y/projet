from fastapi import APIRouter, Depends, Query,HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.main_oeuvre import MainOeuvreCreate, MainOeuvreUpdate
from app.services import main_oeuvre_service
from app.models.main_oeuvre import MainOeuvre
from fastapi import Query
router = APIRouter(prefix="/main-oeuvre", tags=["Main Oeuvre"])


# ➕ CREATE
@router.post("/")
def create(data: MainOeuvreCreate, db: Session = Depends(get_db)):
    return main_oeuvre_service.create(db, data)


# 🔍 GET ALL + LANG
@router.get("/")
def get_all(lang: str = Query("fr"), db: Session = Depends(get_db)):

    data = main_oeuvre_service.get_all(db)

    result = []
    for obj in data:
        print("DEBUG 👉", dir(obj.type_travail))
        result.append({
            "recensement_id": obj.recensement_id,
 
            "type_travail": obj.type_travail.nom_fr,
"sexe": obj.sexe.nom_fr,
"type_temps": obj.type_temps.nom_fr,
            "sexe": getattr(obj.sexe, f"nom_{lang}"),
            "type_temps": getattr(obj.type_temps, f"nom_{lang}"),
            "nb": obj.nb
        })

    return result


# 🔍 GET ONE
@router.get("/one")
def get_one(
    recensement_id: int,
    type_travail_id: int,
    sexe_id: int,
    type_temps_id: int,
    db: Session = Depends(get_db)
):
    return main_oeuvre_service.get_one(
        db,
        recensement_id,
        type_travail_id,
        sexe_id,
        type_temps_id
    )


# ✏️ UPDATE
@router.put("/")
def update(
    recensement_id: int,
    type_travail_id: int,
    sexe_id: int,
    type_temps_id: int,
    data: MainOeuvreUpdate,
    db: Session = Depends(get_db)
):
    obj = db.query(MainOeuvre).filter(
        MainOeuvre.recensement_id == recensement_id,
        MainOeuvre.type_travail_id == type_travail_id,
        MainOeuvre.sexe_id == sexe_id,
        MainOeuvre.type_temps_id == type_temps_id
    ).first()

    if not obj:
        raise HTTPException(status_code=404, detail="Not found")

    obj.nb = data.nb

    db.commit()
    db.refresh(obj)

    return obj
    
    

    
    



    

        
        



# ❌ DELETE
@router.delete("/")
def delete(
    recensement_id: int,
    type_travail_id: int,
    sexe_id: int,
    type_temps_id: int,
    db: Session = Depends(get_db)
):
    return main_oeuvre_service.delete(
        db,
        recensement_id,
        type_travail_id,
        sexe_id,
        type_temps_id
    )