from pydantic import BaseModel

# Base
class SexeBase(BaseModel):
    nom_fr: str
    nom_ar: str

# Create
class SexeCreate(SexeBase):
    pass

# Update
class SexeUpdate(SexeBase):
    pass

# Response
class SexeResponse(SexeBase):
    id: int

    class Config:
        from_attributes = True