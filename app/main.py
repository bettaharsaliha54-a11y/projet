from fastapi import FastAPI
from app.config.database import Base, engine
from app.routers import main_oeuvre
from app.models import recensement, type_materiel, materiel
from app.routers import type_materiel, materiel
from app.models import type_travail, type_temps_travail, sexe, main_oeuvre
from app.routers import type_travail, type_temps_travail, sexe, main_oeuvre
from app.routers import menage
from app.routers import categorie
from app.routers import type_batiment
from app.routers import batiment
app = FastAPI()

Base.metadata.create_all(bind=engine)
Base.metadata.create_all(bind=engine)
app.include_router(type_materiel.router)
app.include_router(materiel.router)
app.include_router(main_oeuvre.router)
app.include_router(type_travail.router)
app.include_router(type_temps_travail.router)
app.include_router(sexe.router)
app.include_router(main_oeuvre.router)
app.include_router(menage.router)
app.include_router(categorie.router)
app.include_router(type_batiment.router)
app.include_router(batiment.router)
from app.routers import recensement

app.include_router(recensement.router)
@app.get("/")   
def root():
    return {"message": "API working 🚀"}