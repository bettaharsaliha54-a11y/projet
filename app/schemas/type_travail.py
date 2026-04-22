from pydantic import BaseModel

class TypeTravailBase(BaseModel):
    nom_fr: str
    nom_ar: str

class TypeTravailCreate(TypeTravailBase):
    pass

class TypeTravailUpdate(TypeTravailBase):
    pass

class TypeTravailResponse(TypeTravailBase):
    id: int

    class Config:
        from_attributes = True