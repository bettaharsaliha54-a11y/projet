from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.menage import MenageCreate, MenageResponse
from app.services.menage_agricole_service import *

router = APIRouter(prefix="/menage-agricole", tags=["Menage"])

@router.post("/", response_model=MenageResponse)
def create(data: MenageCreate, db: Session = Depends(get_db)):
    return create_menage(db, data)


@router.get("/{recensement_id}", response_model=MenageResponse)
def get_one(recensement_id: int, db: Session = Depends(get_db)):
    return get_menage(db, recensement_id)


@router.put("/{recensement_id}", response_model=MenageResponse)
def update(recensement_id: int, data: MenageCreate, db: Session = Depends(get_db)):
    return update_menage(db, recensement_id, data)


@router.delete("/{recensement_id}")
def delete(recensement_id: int, db: Session = Depends(get_db)):
    return delete_menage(db, recensement_id)