from pydantic import BaseModel
from datetime import date


class OrderInputSchema(BaseModel):
    order_number: str
    user_id: int
    car_id: int

class OrderOutSchema(BaseModel):
    id: int
    order_number: str
    user_id: int
    car_id: int
    created_date: date
