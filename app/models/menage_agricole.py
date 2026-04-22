from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base

class MenageAgricole(Base):
    __tablename__ = "menage_agricole"

    recensement_id = Column(Integer, ForeignKey("recensements.id"), primary_key=True)

    nb_personnes = Column(Integer)
    nb_adultes = Column(Integer)
    nb_enfants = Column(Integer)

    recensement = relationship("Recensement", back_populates="menage")