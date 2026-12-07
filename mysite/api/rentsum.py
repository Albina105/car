from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import RentSum
from mysite.schemas.rentsum_schema import RentSumInputSchema, RentSumOutSchema

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


rentsum_router = APIRouter(prefix='/rentsums', tags=['RentSum'])

@rentsum_router.post('/', response_model=RentSumOutSchema)
async def create_rentsum(rentsum: RentSumInputSchema, db: Session = Depends(get_db)):
    rentsum_db = RentSum(**rentsum.dict())
    db.add(rentsum_db)
    db.commit()
    db.refresh(rentsum_db)
    return rentsum_db

@rentsum_router.get('/', response_model=List[RentSumOutSchema])
async def list_rentsums(db: Session = Depends(get_db)):
    return db.query(RentSum).all()

@rentsum_router.get('/{rentsum_id}', response_model=RentSumOutSchema)
async def get_rentsum(rentsum_id: int, db: Session = Depends(get_db)):
    rentsum_db = db.query(RentSum).filter(RentSum.id == rentsum_id).first()
    if not rentsum_db:
        raise HTTPException(detail='RentSum not found', status_code=404)
    return rentsum_db

@rentsum_router.put('/{rentsum_id}', response_model=dict)
async def update_rentsum(rentsum_id: int, rentsum: RentSumInputSchema, db: Session = Depends(get_db)):
    rentsum_db = db.query(RentSum).filter(RentSum.id == rentsum_id).first()
    if not rentsum_db:
        raise HTTPException(detail='RentSum not found', status_code=404)
    for rentsum_key, rentsum_value in rentsum.dict().items():
        setattr(rentsum_db, rentsum_key, rentsum_value)
    db.commit()
    db.refresh(rentsum_db)
    return {'message': 'RentSum была успешно изменена!'}

@rentsum_router.delete('/{rentsum_id}', response_model=dict)
async def delete_rentsum(rentsum_id: int, db: Session = Depends(get_db)):
    rentsum_db = db.query(RentSum).filter(RentSum.id == rentsum_id).first()
    if not rentsum_db:
        raise HTTPException(detail='RentSum not found', status_code=404)
    db.delete(rentsum_db)
    db.commit()
    return {'message': 'RentSum была успешно удалена!'}
