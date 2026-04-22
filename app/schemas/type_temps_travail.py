from pydantic import BaseModel

class TypeTempsBase(BaseModel):
    nom_fr: str
    nom_ar: str

class TypeTempsCreate(TypeTempsBase):
    pass

class TypeTempsUpdate(TypeTempsBase):
    pass

class TypeTempsResponse(TypeTempsBase):
    id: int

    class Config:
        from_attributes = True