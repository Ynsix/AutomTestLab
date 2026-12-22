import pytest

from parking.parking_manager import ParkingManager


def test_short_stay_is_free():
    manager = ParkingManager()
    manager.enter("A111AA", "car")

    assert manager.leave("A111AA") == 0


def test_unknown_car_cannot_leave():
    with pytest.raises(ValueError):
        ParkingManager().leave("B222BB")
