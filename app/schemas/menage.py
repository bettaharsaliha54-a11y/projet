from pydantic import BaseModel

class MenageCreate(BaseModel):
    recensement_id: int
    nb_personnes: int
    nb_adultes: int
    nb_enfants: int


class MenageResponse(MenageCreate):
    class Config:
        orm_mode = True