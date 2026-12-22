"""Данные, с которыми работает парковка."""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class ParkingError(Exception):
    """Операцию на парковке выполнить нельзя."""


class Vehicle(Enum):
    MOTO = "moto"
    CAR = "car"
    TRUCK = "truck"


@dataclass(frozen=True)
class Ticket:
    """Талон, который выдаётся при въезде."""

    plate: str
    vehicle: Vehicle
    start: datetime


@dataclass(frozen=True)
class Receipt:
    """Чек, который выдаётся при выезде."""

    ticket: Ticket
    end: datetime
    total: float
