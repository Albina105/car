from pydantic import BaseModel
from datetime import date


class CarInputSchema(BaseModel):
    car_name: str
    car_make: str
    car_model: str
    car_number: str
    car_photo: str
    is_actual: bool = True
    description: str
    taxi_park_id: int

class CarOutSchema(BaseModel):
    id: int
    car_name: str
    car_make: str
    car_model: str
    car_number: str
    car_photo: str
    is_actual: bool
    description: str
    taxi_park_id: int
    created_date: date
