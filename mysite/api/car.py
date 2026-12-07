from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import Car
from mysite.schemas.car_schema import CarInputSchema, CarOutSchema

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


car_router = APIRouter(prefix='/cars', tags=['Car'])

@car_router.post('/', response_model=CarOutSchema)
async def create_car(car: CarInputSchema, db: Session = Depends(get_db)):
    car_db = Car(**car.dict())
    db.add(car_db)
    db.commit()
    db.refresh(car_db)
    return car_db

@car_router.get('/', response_model=List[CarOutSchema])
async def list_cars(db: Session = Depends(get_db)):
    return db.query(Car).all()

@car_router.get('/{car_id}', response_model=CarOutSchema)
async def get_car(car_id: int, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(detail='Car not found', status_code=404)
    return car_db

@car_router.put('/{car_id}', response_model=dict)
async def update_car(car_id: int, car: CarInputSchema, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(detail='Car not found', status_code=404)
    for car_key, car_value in car.dict().items():
        setattr(car_db, car_key, car_value)
    db.commit()
    db.refresh(car_db)
    return {'message': 'Car была успешно изменена!'}

@car_router.delete('/{car_id}', response_model=dict)
async def delete_car(car_id: int, db: Session = Depends(get_db)):
    car_db = db.query(Car).filter(Car.id == car_id).first()
    if not car_db:
        raise HTTPException(detail='Car not found', status_code=404)
    db.delete(car_db)
    db.commit()
    return {'message': 'Car была успешно удалена!'}
