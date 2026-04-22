from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app.schemas.type_materiel import TypeMaterielCreate, TypeMaterielUpdate
from app.services import type_materiel_service

router = APIRouter(prefix="/type_materiel", tags=["type_materiel"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data: TypeMaterielCreate, db: Session = Depends(get_db)):
    return type_materiel_service.create(db, data)

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return type_materiel_service.get_all(db)

@router.put("/{id}")
def update(id: int, data: TypeMaterielUpdate, db: Session = Depends(get_db)):
    return type_materiel_service.update(db, id, data)

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return type_materiel_service.delete(db, id)