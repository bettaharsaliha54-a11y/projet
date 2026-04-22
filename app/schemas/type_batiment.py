from pydantic import BaseModel

class TypeBatimentCreate(BaseModel):
    nom_fr: str
    nom_ar: str


class TypeBatimentResponse(BaseModel):
    id: int
    nom_fr: str
    nom_ar: str

    class Config:
        from_attributes = True