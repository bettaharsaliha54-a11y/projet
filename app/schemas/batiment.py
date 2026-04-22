from pydantic import BaseModel
from app.schemas.type_batiment import TypeBatimentResponse


# 🔹 Create
class BatimentCreate(BaseModel):
    recensement_id: int
    type_batiment_id: int
    nombre: int
    surface: float


# 🔹 Update
class BatimentUpdate(BaseModel):
    recensement_id: int
    type_batiment_id: int
    nombre: int
    surface: float


# 🔹 Response (🔥 فيه relation)
class BatimentResponse(BaseModel):
    id: int
    nombre: int
    surface: float

    type_batiment: TypeBatimentResponse  # 🔥 nested

    class Config:
        orm_mode = True