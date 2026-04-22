from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import SessionLocal
from app.schemas.batiment import BatimentCreate, BatimentResponse
from app.services.batiment_service import (
    create_batiment,
    get_all_batiments,
    get_batiment,
    update_batiment,
    delete_batiment
)

router = APIRouter(
    prefix="/batiments",
    tags=["Batiments"]
)

# ---------------------------
# DB connection
# ---------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------------------
# CREATE
# ---------------------------
@router.post("/", response_model=BatimentResponse)
def create(data: BatimentCreate, db: Session = Depends(get_db)):
    return create_batiment(db, data)


# ---------------------------
# GET ALL
# ---------------------------
@router.get("/", response_model=list[BatimentResponse])
def get_all(db: Session = Depends(get_db)):
    return get_all_batiments(db)


# ---------------------------
# GET ONE
# ---------------------------
@router.get("/{id}", response_model=BatimentResponse)
def get_one(id: int, db: Session = Depends(get_db)):
    result = get_batiment(db, id)

    if not result:
        raise HTTPException(status_code=404, detail="Batiment not found")

    return result


# ---------------------------
# UPDATE
# ---------------------------
@router.put("/{id}", response_model=BatimentResponse)
def update(id: int, data: BatimentCreate, db: Session = Depends(get_db)):
    result = update_batiment(db, id, data)

    if not result:
        raise HTTPException(status_code=404, detail="Batiment not found")

    return result


# ---------------------------
# DELETE
# ---------------------------
@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    result = delete_batiment(db, id)

    if not result:
        raise HTTPException(status_code=404, detail="Batiment not found")

    return {"message": "Deleted successfully"}