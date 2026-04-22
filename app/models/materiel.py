from sqlalchemy import Column, Integer, ForeignKey
from app.config.database import Base

class Materiel(Base):
    __tablename__= "materiels"

    recensement_id = Column(Integer, ForeignKey("recensements.id"), primary_key=True)
    type_materiel_id = Column(Integer, ForeignKey("type_materiel.id"), primary_key=True)
    nombre = Column(Integer, nullable=False)