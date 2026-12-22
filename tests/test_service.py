"""Тесты въезда и выезда. Часы и хранилище заменены mock-объектами."""

from datetime import datetime
from unittest.mock import create_autospec

import pytest

from parking.interfaces import Clock, ReceiptStorage
from parking.models import ParkingError, Ticket, Vehicle
from parking.service import ParkingService
from parking.tariff import TariffCalculator

PLATE = "A111AA"
NOON = datetime(2026, 12, 1, 12, 0)
TWO_HOURS_LATER = datetime(2026, 12, 1, 14, 0)


@pytest.fixture
def clock():
    clock = create_autospec(Clock, instance=True)
    clock.now.side_effect = [NOON, TWO_HOURS_LATER]
    return clock


@pytest.fixture
def storage():
    return create_autospec(ReceiptStorage, instance=True)


@pytest.fixture
def service(clock, storage):
    return ParkingService(TariffCalculator(), clock, storage)


def test_enter_returns_ticket_with_time_from_clock(service):
    assert service.enter(PLATE, Vehicle.CAR) == Ticket(PLATE, Vehicle.CAR, NOON)


def test_enter_without_plate_is_rejected(service, clock):
    with pytest.raises(ParkingError, match="Не указан номер машины"):
        service.enter("", Vehicle.CAR)

    clock.now.assert_not_called()


def test_same_car_cannot_enter_twice(service):
    service.enter(PLATE, Vehicle.CAR)

    with pytest.raises(ParkingError, match="уже на парковке"):
        service.enter(PLATE, Vehicle.CAR)


@pytest.mark.parametrize("has_card, total", [(False, 200), (True, 160)])
def test_leave_saves_receipt(service, storage, has_card, total):
    service.enter(PLATE, Vehicle.CAR)

    receipt = service.leave(PLATE, has_card)

    assert receipt.end == TWO_HOURS_LATER
    assert receipt.total == total
    storage.save.assert_called_once_with(receipt)


def test_unknown_car_cannot_leave(service, storage):
    with pytest.raises(ParkingError, match="Машины нет на парковке"):
        service.leave(PLATE)

    storage.save.assert_not_called()


def test_car_cannot_leave_twice(service):
    service.enter(PLATE, Vehicle.CAR)
    service.leave(PLATE)

    with pytest.raises(ParkingError, match="Машины нет на парковке"):
        service.leave(PLATE)


def test_car_stays_when_receipt_is_not_saved(service, clock, storage):
    clock.now.side_effect = [NOON, TWO_HOURS_LATER, TWO_HOURS_LATER]
    storage.save.side_effect = [OSError("диск заполнен"), None]
    service.enter(PLATE, Vehicle.CAR)

    with pytest.raises(ParkingError, match="Не удалось сохранить чек"):
        service.leave(PLATE)

    assert service.leave(PLATE).total == 200
