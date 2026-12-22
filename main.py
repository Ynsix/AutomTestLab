"""Пример работы: машина заезжает на парковку и сразу выезжает."""

from parking.parking_manager import ParkingManager

manager = ParkingManager()
manager.enter("A111AA", "car")
print("К оплате:", manager.leave("A111AA"))
