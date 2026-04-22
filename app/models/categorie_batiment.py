from sqlalchemy import Column, Integer, String
from app.config.database import Base

class CategorieBatiment(Base):
    __tablename__ = "categorie_batiment"

    id = Column(Integer, primary_key=True, index=True)
    nom_fr = Column(String, nullable=False)
    nom_ar = Column(String, nullable=False)