from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.type_temps_travail import TypeTempsCreate, TypeTempsUpdate
from app.services import type_temps_travail_service

router = APIRouter(prefix="/type-temps", tags=["Type Temps"])


@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return type_temps_travail_service.get_all(db)


@router.post("/")
def create(data: TypeTempsCreate, db: Session = Depends(get_db)):
    return type_temps_travail_service.create(db, data)


@router.put("/{id}")
def update(id: int, data: TypeTempsUpdate, db: Session = Depends(get_db)):
    return type_temps_travail_service.update(db, id, data)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return type_temps_travail_service.delete(db, id)