"""Правила расчёта стоимости."""

from datetime import datetime, timedelta

from parking.models import ParkingError, Vehicle


class TariffCalculator:
    FREE_TIME = timedelta(minutes=15)
    CARD_DISCOUNT = 0.2

    def hour_rate(self, vehicle: Vehicle) -> int:
        """Дневная цена одного часа в рублях."""
        match vehicle:
            case Vehicle.MOTO:
                return 50
            case Vehicle.CAR:
                return 100
            case Vehicle.TRUCK:
                return 200
            case _:
                raise ParkingError(f"Нет тарифа для типа машины: {vehicle}")

    def calculate(
        self, vehicle: Vehicle, start: datetime, end: datetime, has_card: bool = False
    ) -> float:
        """Каждый начатый час оплачивается полностью, ночной час стоит вдвое дешевле."""
        if end < start:
            raise ParkingError("Время выезда раньше времени въезда")
        rate = self.hour_rate(vehicle)
        if end - start <= self.FREE_TIME:
            return 0

        total = 0
        hour = start
        while hour < end:
            if self._is_night(hour):
                total += rate / 2
            else:
                total += rate
            hour += timedelta(hours=1)

        if has_card:
            total *= 1 - self.CARD_DISCOUNT
        return round(total, 2)

    @staticmethod
    def _is_night(moment: datetime) -> bool:
        return moment.hour >= 23 or moment.hour < 7
