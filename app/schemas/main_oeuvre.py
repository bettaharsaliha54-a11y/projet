from pydantic import BaseModel, Field

class MainOeuvreBase(BaseModel):
    recensement_id: int
    type_travail_id: int
    sexe_id: int
    type_temps_id: int
    nb: int = Field(ge=0)

class MainOeuvreCreate(MainOeuvreBase):
    pass

class MainOeuvreUpdate(BaseModel):
    nb: int = Field(ge=0)

class MainOeuvreResponse(BaseModel):
    recensement_id: int
    type_travail_id: int
    sexe_id: int
    type_temps_id: int
    nb: int

    class Config:
        from_attributes = True