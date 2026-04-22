from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import SessionLocal
from app.schemas.recensement import RecensementCreate, RecensementUpdate
from app.services import recensement_service

router = APIRouter(prefix="/recensements", tags=["recensements"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data: RecensementCreate, db: Session = Depends(get_db)):
    return recensement_service.create(db, data)

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return recensement_service.get_all(db)

@router.get("/{id}")
def get_one(id: int, db: Session = Depends(get_db)):
    return recensement_service.get_one(db, id)

@router.put("/{id}")
def update(id: int, data: RecensementUpdate, db: Session = Depends(get_db)):
    return recensement_service.update(db, id, data)

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return recensement_service.delete(db, id)