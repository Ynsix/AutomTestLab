"""Тесты правил расчёта стоимости."""

from datetime import datetime, timedelta

import pytest

from parking.models import ParkingError, Vehicle
from parking.tariff import TariffCalculator

NOON = datetime(2026, 12, 1, 12, 0)


@pytest.fixture
def tariff():
    return TariffCalculator()


@pytest.mark.parametrize(
    "vehicle, rate", [(Vehicle.MOTO, 50), (Vehicle.CAR, 100), (Vehicle.TRUCK, 200)]
)
def test_hour_rate(tariff, vehicle, rate):
    assert tariff.hour_rate(vehicle) == rate


def test_unknown_vehicle_has_no_rate(tariff):
    with pytest.raises(ParkingError, match="Нет тарифа"):
        tariff.hour_rate("bicycle")


@pytest.mark.parametrize(
    "minutes, total",
    [
        (0, 0),
        (15, 0),  # последняя бесплатная минута
        (16, 100),  # уже платный первый час
        (60, 100),
        (61, 200),  # начатый второй час оплачивается полностью
    ],
)
def test_day_price(tariff, minutes, total):
    end = NOON + timedelta(minutes=minutes)
    assert tariff.calculate(Vehicle.CAR, NOON, end) == total


@pytest.mark.parametrize(
    "start_hour, total",
    [(22, 100), (23, 50), (0, 50), (6, 50), (7, 100)],
)
def test_night_hour_costs_half(tariff, start_hour, total):
    start = datetime(2026, 12, 1, start_hour, 0)
    assert tariff.calculate(Vehicle.CAR, start, start + timedelta(hours=1)) == total


def test_full_day(tariff):
    # 16 дневных часов по 100 рублей и 8 ночных по 50
    assert tariff.calculate(Vehicle.CAR, NOON, NOON + timedelta(days=1)) == 2000


def test_card_gives_discount(tariff):
    end = NOON + timedelta(hours=3)
    assert tariff.calculate(Vehicle.TRUCK, NOON, end, has_card=True) == 480


def test_leaving_before_entering_is_rejected(tariff):
    with pytest.raises(ParkingError, match="раньше времени въезда"):
        tariff.calculate(Vehicle.CAR, NOON, NOON - timedelta(minutes=1))
