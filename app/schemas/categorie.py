from pydantic import BaseModel

class CategorieBase(BaseModel):
    nom_fr: str
    nom_ar: str

class CategorieCreate(CategorieBase):
    pass

class CategorieResponse(BaseModel):
    id: int
    nom: str

    class Config:
        from_attributes = True