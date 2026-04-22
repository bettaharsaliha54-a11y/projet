from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.sexe import SexeCreate, SexeUpdate
import app.services.sexe_servicee as sexe_service

router = APIRouter(prefix="/sexe", tags=["Sexe"])


@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return sexe_service.get_all(db)


@router.post("/")
def create(data: SexeCreate, db: Session = Depends(get_db)):
    return sexe_service.create(db, data)


@router.put("/{id}")
def update(id: int, data: SexeUpdate, db: Session = Depends(get_db)):
    return sexe_service.update(db, id, data)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return sexe_service.delete(db, id)