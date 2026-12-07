from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import TaxiPark
from mysite.schemas.taxipark_schema import TaxiParkInputSchema, TaxiParkOutSchema

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


taxipark_router = APIRouter(prefix='/taxiparks', tags=['TaxiPark'])

@taxipark_router.post('/', response_model=TaxiParkOutSchema)
async def create_taxipark(taxipark: TaxiParkInputSchema, db: Session = Depends(get_db)):
    taxipark_db = TaxiPark(**taxipark.dict())
    db.add(taxipark_db)
    db.commit()
    db.refresh(taxipark_db)
    return taxipark_db

@taxipark_router.get('/', response_model=List[TaxiParkOutSchema])
async def list_taxiparks(db: Session = Depends(get_db)):
    return db.query(TaxiPark).all()

@taxipark_router.get('/{taxipark_id}', response_model=TaxiParkOutSchema)
async def get_taxipark(taxipark_id: int, db: Session = Depends(get_db)):
    taxipark_db = db.query(TaxiPark).filter(TaxiPark.id == taxipark_id).first()
    if not taxipark_db:
        raise HTTPException(detail='TaxiPark not found', status_code=404)
    return taxipark_db

@taxipark_router.put('/{taxipark_id}', response_model=dict)
async def update_taxipark(taxipark_id: int, taxipark: TaxiParkInputSchema, db: Session = Depends(get_db)):
    taxipark_db = db.query(TaxiPark).filter(TaxiPark.id == taxipark_id).first()
    if not taxipark_db:
        raise HTTPException(detail='TaxiPark not found', status_code=404)
    for taxipark_key, taxipark_value in taxipark.dict().items():
        setattr(taxipark_db, taxipark_key, taxipark_value)
    db.commit()
    db.refresh(taxipark_db)
    return {'message': 'TaxiPark был успешно изменен!'}

@taxipark_router.delete('/{taxipark_id}', response_model=dict)
async def delete_taxipark(taxipark_id: int, db: Session = Depends(get_db)):
    taxipark_db = db.query(TaxiPark).filter(TaxiPark.id == taxipark_id).first()
    if not taxipark_db:
        raise HTTPException(detail='TaxiPark not found', status_code=404)
    db.delete(taxipark_db)
    db.commit()
    return {'message': 'TaxiPark был успешно удален!'}
