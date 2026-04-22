from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base

class MainOeuvre(Base):
    __tablename__ = "main_oeuvre"

    recensement_id = Column(Integer, ForeignKey("recensements.id"), primary_key=True)
    type_travail_id = Column(Integer, ForeignKey("type_travail.id"), primary_key=True)
    sexe_id = Column(Integer, ForeignKey("sexe.id"), primary_key=True)
    type_temps_id = Column(Integer, ForeignKey("type_temps_travail.id"), primary_key=True)

    nb = Column(Integer, nullable=False)

    type_travail = relationship("TypeTravail")
    sexe = relationship("Sexe")
    type_temps = relationship("TypeTempsTravail")