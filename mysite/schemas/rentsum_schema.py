from pydantic import BaseModel
from datetime import date


class RentSumInputSchema(BaseModel):
    order_id: int
    photo: str
    total_sum: int

class RentSumOutSchema(BaseModel):
    id: int
    order_id: int
    photo: str
    total_sum: int
    created_date: date
