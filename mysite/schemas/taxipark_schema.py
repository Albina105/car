from pydantic import BaseModel
from datetime import date


class TaxiParkInputSchema(BaseModel):
    name: str
    city: str
    description: str
    owner_id: int

class TaxiParkOutSchema(BaseModel):
    id: int
    name: str
    city: str
    description: str
    owner_id: int
    created_date: date
