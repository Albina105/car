from fastapi import FastAPI
from mysite.admin.setup import setup_admin
from mysite.api import auth, taxipark, car, order, rentsum
import uvicorn


car_app = FastAPI()

car_app.include_router(auth.auth_router)
car_app.include_router(taxipark.taxipark_router)
car_app.include_router(car.car_router)
car_app.include_router(order.order_router)
car_app.include_router(rentsum.rentsum_router)
setup_admin(car_app)


if __name__ == '__main__':
    uvicorn.run(car_app, host="127.0.0.1", port=8000)
