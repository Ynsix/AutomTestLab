"""Учёт машин на парковке и расчёт оплаты."""

from datetime import datetime, timedelta


class ParkingManager:
    def __init__(self):
        self.tickets = {}

    def enter(self, plate, vehicle):
        if not plate:
            raise ValueError("Не указан номер машины")
        if plate in self.tickets:
            raise ValueError("Машина уже на парковке")
        if vehicle not in ("moto", "car", "truck"):
            raise ValueError("Неизвестный тип машины")
        self.tickets[plate] = (vehicle, datetime.now())

    def leave(self, plate, has_card=False):
        if plate not in self.tickets:
            raise ValueError("Машины нет на парковке")
        vehicle, start = self.tickets[plate]
        end = datetime.now()

        if vehicle == "moto":
            rate = 50
        elif vehicle == "car":
            rate = 100
        else:
            rate = 200

        total = 0
        if end - start > timedelta(minutes=15):
            hour = start
            while hour < end:
                if hour.hour >= 23 or hour.hour < 7:
                    total += rate / 2
                else:
                    total += rate
                hour += timedelta(hours=1)
        if has_card:
            total = total * 0.8

        try:
            with open("receipts.txt", "a", encoding="utf-8") as file:
                file.write(f"{plate};{vehicle};{start};{end};{total}\n")
        except OSError:
            raise ValueError("Не удалось сохранить чек")

        del self.tickets[plate]
        return total
