"""Пример работы: машина заезжает на парковку и сразу выезжает."""

from pathlib import Path

from parking.adapters import FileReceiptStorage, SystemClock
from parking.models import Vehicle
from parking.service import ParkingService
from parking.tariff import TariffCalculator

service = ParkingService(
    TariffCalculator(), SystemClock(), FileReceiptStorage(Path("receipts.txt"))
)
service.enter("A111AA", Vehicle.CAR)
print("К оплате:", service.leave("A111AA").total)
