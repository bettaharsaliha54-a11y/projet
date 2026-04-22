from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.config.database import Base


class Recensement(Base):
    __tablename__ = "recensements"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)

    # ✅ relation مع menage
    menage = relationship(
        "MenageAgricole",
        back_populates="recensement",
        uselist=False
    )

    # 🔥 ضروري تضيف هذا
    batiments = relationship(
        "Batiment",
        back_populates="recensement"
    )