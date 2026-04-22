from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import SessionLocal

from app.schemas.type_batiment import (
    TypeBatimentCreate,
    TypeBatimentResponse
)

from app.services.type_batiment_service import (
    create_type,
    get_all_types,
    get_type,
    update_type,
    delete_type
)

# ✅ تعريف الراوتر
router = APIRouter(
    prefix="/batiments/types",
    tags=["Types Batiment"]
)

# ✅ DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ============================
# ✅ GET ALL
# ============================
@router.get("/", response_model=list[TypeBatimentResponse])
def get_types(db: Session = Depends(get_db)):
    return get_all_types(db)

# ============================
# ✅ CREATE
# ============================
@router.post("/", response_model=TypeBatimentResponse)
def create(data: TypeBatimentCreate, db: Session = Depends(get_db)):
    return create_type(db, data)

# ============================
# ✅ GET ONE
# ============================
@router.get("/{id}", response_model=TypeBatimentResponse)
def get_one(id: int, db: Session = Depends(get_db)):
    result = get_type(db, id)
    if not result:
        raise HTTPException(status_code=404, detail="Type Batiment not found")
    return result

# ============================
# ✅ UPDATE
# ============================
@router.put("/{id}", response_model=TypeBatimentResponse)
def update(id: int, data: TypeBatimentCreate, db: Session = Depends(get_db)):
    result = update_type(db, id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Type Batiment not found")
    return result

# ============================
# ✅ DELETE
# ============================
@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    result = delete_type(db, id)
    if not result:
        raise HTTPException(status_code=404, detail="Type Batiment not found")
    return {"message": "Deleted successfully"}