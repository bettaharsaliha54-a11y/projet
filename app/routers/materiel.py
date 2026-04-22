from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app.schemas.materiel import MaterielCreate, MaterielUpdate
from app.services import materiel_service

router = APIRouter(prefix="/materiels", tags=["materiels"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data: MaterielCreate, db: Session = Depends(get_db)):
    return materiel_service.create(db, data)

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return materiel_service.get_all(db)

@router.put("/{recensement_id}/{type_materiel_id}")
def update(recensement_id: int, type_materiel_id: int, data: MaterielUpdate, db: Session = Depends(get_db)):
    return materiel_service.update(db, recensement_id, type_materiel_id, data)

@router.delete("/{recensement_id}/{type_materiel_id}")
def delete(recensement_id: int, type_materiel_id: int, db: Session = Depends(get_db)):
    return materiel_service.delete(db, recensement_id, type_materiel_id)