"""Проверка производительности расчёта стоимости."""

import cProfile
import pstats
import timeit
from datetime import datetime, timedelta

from parking.models import Vehicle
from parking.tariff import TariffCalculator

START = datetime(2026, 12, 1, 12, 0)
REPEATS = 1000


def calculate(hours: int) -> float:
    return TariffCalculator().calculate(Vehicle.CAR, START, START + timedelta(hours=hours))


def main() -> None:
    print(f"Среднее время одного расчёта ({REPEATS} повторов)")
    for hours in (3, 24, 720):
        seconds = timeit.timeit(lambda: calculate(hours), number=REPEATS)
        print(f"  стоянка {hours:>3} ч: {seconds / REPEATS * 1_000_000:8.1f} мкс")

    print("\nПрофиль расчёта для стоянки 720 ч")
    profiler = cProfile.Profile()
    profiler.enable()
    for _ in range(REPEATS):
        calculate(720)
    profiler.disable()
    pstats.Stats(profiler).strip_dirs().sort_stats("tottime").print_stats(4)


if __name__ == "__main__":
    main()
