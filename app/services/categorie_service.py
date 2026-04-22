from sqlalchemy.orm import Session
from app.models.categorie_batiment import CategorieBatiment


# CREATE
def create_categorie(db: Session, nom_fr: str, nom_ar: str):
    cat = CategorieBatiment(nom_fr=nom_fr, nom_ar=nom_ar)
    db.add(cat)
    db.commit()
    db.refresh(cat)
    return cat


# GET ALL (multi-lang)
def get_categories(db: Session, lang: str = "fr"):
    cats = db.query(CategorieBatiment).all()

    result = []
    for c in cats:
        result.append({
            "id": c.id,
            "nom": c.nom_ar if lang == "ar" else c.nom_fr
        })

    return result


# GET ONE
def get_categorie_by_id(db: Session, id: int):
    return db.query(CategorieBatiment).filter(CategorieBatiment.id == id).first()


# UPDATE
def update_categorie(db: Session, id: int, nom_fr: str, nom_ar: str):
    cat = get_categorie_by_id(db, id)

    if not cat:
        return None

    cat.nom_fr = nom_fr
    cat.nom_ar = nom_ar

    db.commit()
    db.refresh(cat)
    return cat


# DELETE
def delete_categorie(db: Session, id: int):
    cat = get_categorie_by_id(db, id)

    if not cat:
        return False

    db.delete(cat)
    db.commit()
    return True