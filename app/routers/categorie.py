from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.schemas.categorie import CategorieCreate
from app.models.categorie_batiment import CategorieBatiment

router = APIRouter(
    prefix="/batiments/categories",
    tags=["Categories Batiment"]
)

# =========================
# CREATE
# =========================
@router.post("/")
def create_categorie(data: CategorieCreate, db: Session = Depends(get_db)):
    cat = CategorieBatiment(
        nom_fr=data.nom_fr,
        nom_ar=data.nom_ar
    )

    db.add(cat)
    db.commit()
    db.refresh(cat)

    return cat


# =========================
# GET ALL (multi-lang)
# =========================
@router.get("/")
def get_categories(lang: str = "fr", db: Session = Depends(get_db)):
    cats = db.query(CategorieBatiment).all()

    result = []
    for c in cats:
        result.append({
            "id": c.id,
            "nom": c.nom_ar if lang == "ar" else c.nom_fr
        })

    return result


# =========================
# GET ONE
# =========================
@router.get("/{id}")
def get_categorie(id: int, db: Session = Depends(get_db)):
    cat = db.query(CategorieBatiment).filter(CategorieBatiment.id == id).first()

    if not cat:
        raise HTTPException(status_code=404, detail="Categorie not found")

    return cat


# =========================
# UPDATE
# =========================
@router.put("/{id}")
def update_categorie(id: int, data: CategorieCreate, db: Session = Depends(get_db)):
    cat = db.query(CategorieBatiment).filter(CategorieBatiment.id == id).first()

    if not cat:
        raise HTTPException(status_code=404, detail="Categorie not found")

    cat.nom_fr = data.nom_fr
    cat.nom_ar = data.nom_ar

    db.commit()
    db.refresh(cat)

    return cat


# =========================
# DELETE
# =========================
@router.delete("/{id}")
def delete_categorie(id: int, db: Session = Depends(get_db)):
    cat = db.query(CategorieBatiment).filter(CategorieBatiment.id == id).first()

    if not cat:
        raise HTTPException(status_code=404, detail="Categorie not found")

    db.delete(cat)
    db.commit()

    return {"message": "Deleted successfully"}