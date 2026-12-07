from mysite.database.models import User, RefreshToken, TaxiPark, Car, Order, RentSum

from sqladmin import ModelView


class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.username, User.phone_number, User.role]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.user_id, RefreshToken.created_at]

class TaxiParkAdmin(ModelView, model=TaxiPark):
    column_list = [TaxiPark.id, TaxiPark.name, TaxiPark.city, TaxiPark.owner_id]

class CarAdmin(ModelView, model=Car):
    column_list = [Car.id, Car.car_name, Car.car_number, Car.is_actual, Car.taxi_park_id]

class OrderAdmin(ModelView, model=Order):
    column_list = [Order.id, Order.order_number, Order.user_id, Order.car_id]

class RentSumAdmin(ModelView, model=RentSum):
    column_list = [RentSum.id, RentSum.order_id, RentSum.total_sum, RentSum.created_date]
