from fastapi import FastAPI
from app.config.database import Base, engine
# models
from app.models import materiel, recensement, type_materiel
# routers
from app.routers import materiel
from app.routers import recensement
from app.routers import type_materiel
app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(materiel.router)
app.include_router(recensement.router)
app.include_router(type_materiel.router)
@app.get("/")
def root():
    return {"message": "API is working 🚀"}