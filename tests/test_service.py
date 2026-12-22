"""Тесты въезда и выезда."""

from unittest.mock import create_autospec

import pytest

from parking.adapters import SystemClock
from parking.interfaces import ReceiptStorage
from parking.models import ParkingError, Vehicle
from parking.service import ParkingService
from parking.tariff import TariffCalculator


def make_service():
    return ParkingService(
        TariffCalculator(), SystemClock(), create_autospec(ReceiptStorage, instance=True)
    )


def test_short_stay_is_free():
    service = make_service()
    service.enter("A111AA", Vehicle.CAR)

    assert service.leave("A111AA").total == 0


def test_unknown_car_cannot_leave():
    with pytest.raises(ParkingError):
        make_service().leave("B222BB")
