from pydantic import BaseModel

class MaterielCreate(BaseModel):
    recensement_id: int
    type_materiel_id: int
    nombre: int

class MaterielUpdate(BaseModel):
    nombre: int