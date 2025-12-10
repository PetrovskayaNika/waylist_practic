from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False)  # 'driver' or 'dispatcher'

    trips = relationship('Trip', back_populates='driver')


class Vehicle(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    reg_number = Column(String, nullable=True)

    trips = relationship('Trip', back_populates='vehicle')


class Trip(Base):
    __tablename__ = 'trips'
    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    vehicle_id = Column(Integer, ForeignKey('vehicles.id'), nullable=False)
    start_odometer = Column(Float, nullable=True)
    end_odometer = Column(Float, nullable=True)
    med_check = Column(Boolean, default=False)
    status = Column(String, default='open')
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)

    driver = relationship('User', back_populates='trips')
    vehicle = relationship('Vehicle', back_populates='trips')
