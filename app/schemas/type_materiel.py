from pydantic import BaseModel

class TypeMaterielCreate(BaseModel):
    nom_ar: str

    
    nom_fr: str

class TypeMaterielUpdate(TypeMaterielCreate):
    pass