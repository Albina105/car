from .db import Base
from sqlalchemy import Integer, String, ForeignKey, DateTime, Text, Enum, Date, Boolean
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime, date
from typing import List
from enum import Enum as PyEnum


class UserRole(str, PyEnum):
    owner = 'owner'
    client = 'client'
    manager = 'manager'


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    phone_number: Mapped[str] = mapped_column(String(32), unique=True)
    password: Mapped[str] = mapped_column(String(256), nullable=False)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.client)
    registered_date: Mapped[date] = mapped_column(Date, default=date.today)
    owner_parks: Mapped[List['TaxiPark']] = relationship(back_populates='owner',
                                                         cascade='all, delete-orphan')
    user_orders: Mapped[List['Order']] = relationship(back_populates='user',
                                                      cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')

    def __str__(self):
        return self.username


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token_user: Mapped[User] = relationship(back_populates='user_token')
    token: Mapped[str] = mapped_column(String(512), unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    def __str__(self):
        return f'{self.token_user}, {self.token}'


class TaxiPark(Base):
    __tablename__ = 'taxi_park'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    name: Mapped[str] = mapped_column(String(64))
    city: Mapped[str] = mapped_column(String(64))
    description: Mapped[str] = mapped_column(Text)
    owner_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    owner: Mapped[User] = relationship(back_populates='owner_parks')
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    park_cars: Mapped[List['Car']] = relationship(back_populates='taxi_park',
                                                  cascade='all, delete-orphan')

    def __str__(self):
        return self.name


class Car(Base):
    __tablename__ = 'car'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    car_name: Mapped[str] = mapped_column(String(64))
    car_make: Mapped[str] = mapped_column(String(64))
    car_model: Mapped[str] = mapped_column(String(64))
    car_number: Mapped[str] = mapped_column(String(32), unique=True)
    car_photo: Mapped[str] = mapped_column(String(256))
    is_actual: Mapped[bool] = mapped_column(Boolean, default=True)
    description: Mapped[str] = mapped_column(Text)
    taxi_park_id: Mapped[int] = mapped_column(ForeignKey('taxi_park.id'))
    taxi_park: Mapped[TaxiPark] = relationship(back_populates='park_cars')
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    car_orders: Mapped[List['Order']] = relationship(back_populates='car',
                                                     cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.car_name}, {self.car_number}'


class Order(Base):
    __tablename__ = 'order'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    order_number: Mapped[str] = mapped_column(String(32), unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    user: Mapped[User] = relationship(back_populates='user_orders')
    car_id: Mapped[int] = mapped_column(ForeignKey('car.id'))
    car: Mapped[Car] = relationship(back_populates='car_orders')
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    order_rents: Mapped[List['RentSum']] = relationship(back_populates='order',
                                                        cascade='all, delete-orphan')

    def __str__(self):
        return self.order_number


class RentSum(Base):
    __tablename__ = 'rent_sum'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey('order.id'))
    order: Mapped[Order] = relationship(back_populates='order_rents')
    photo: Mapped[str] = mapped_column(String(256))
    total_sum: Mapped[int] = mapped_column(Integer)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    def __str__(self):
        return f'{self.order}, {self.total_sum}'
