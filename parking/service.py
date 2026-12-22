"""Въезд и выезд машин."""

from parking.interfaces import Clock, ReceiptStorage
from parking.models import ParkingError, Receipt, Ticket, Vehicle
from parking.tariff import TariffCalculator


class ParkingService:
    """Часы и хранилище передаются снаружи, поэтому в тестах их легко подменить."""

    def __init__(self, tariff: TariffCalculator, clock: Clock, storage: ReceiptStorage):
        self._tariff = tariff
        self._clock = clock
        self._storage = storage
        self._tickets: dict[str, Ticket] = {}

    def enter(self, plate: str, vehicle: Vehicle) -> Ticket:
        if not plate:
            raise ParkingError("Не указан номер машины")
        if plate in self._tickets:
            raise ParkingError("Машина уже на парковке")
        ticket = Ticket(plate, vehicle, self._clock.now())
        self._tickets[plate] = ticket
        return ticket

    def leave(self, plate: str, has_card: bool = False) -> Receipt:
        if plate not in self._tickets:
            raise ParkingError("Машины нет на парковке")
        ticket = self._tickets[plate]
        end = self._clock.now()
        total = self._tariff.calculate(ticket.vehicle, ticket.start, end, has_card)
        receipt = Receipt(ticket, end, total)

        try:
            self._storage.save(receipt)
        except OSError as error:
            raise ParkingError("Не удалось сохранить чек") from error

        del self._tickets[plate]
        return receipt
