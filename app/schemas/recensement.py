from pydantic import BaseModel

class RecensementCreate(BaseModel):
    nom: str

class RecensementUpdate(RecensementCreate):
    pass