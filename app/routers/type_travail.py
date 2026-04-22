from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.type_travail import TypeTravailCreate, TypeTravailUpdate
from app.services import type_travail_service

router = APIRouter(prefix="/type-travail", tags=["Type Travail"])


@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return type_travail_service.get_all(db)


@router.post("/")
def create(data: TypeTravailCreate, db: Session = Depends(get_db)):
    return type_travail_service.create(db, data)


@router.put("/{id}")
def update(id: int, data: TypeTravailUpdate, db: Session = Depends(get_db)):
    return type_travail_service.update(db, id, data)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return type_travail_service.delete(db, id)