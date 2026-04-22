from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.config.database import Base


class Batiment(Base):
    __tablename__ = "batiments"

    id = Column(Integer, primary_key=True, index=True)
    recensement_id = Column(Integer, ForeignKey("recensements.id"))
    type_batiment_id = Column(Integer, ForeignKey("type_batiments.id"))
    nombre = Column(Integer)
    surface = Column(Float)

    # 🔥 العلاقات
    type_batiment = relationship("TypeBatiment", back_populates="batiments")
    recensement = relationship("Recensement", back_populates="batiments")