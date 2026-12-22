"""Тесты рабочих реализаций: системных часов и файла с чеками."""

from datetime import datetime

from parking.adapters import FileReceiptStorage, SystemClock
from parking.models import Receipt, Ticket, Vehicle


def test_system_clock_returns_current_time():
    before = datetime.now()
    assert before <= SystemClock().now() <= datetime.now()


def test_receipts_are_appended_to_file(tmp_path):
    path = tmp_path / "receipts.txt"
    storage = FileReceiptStorage(path)
    ticket = Ticket("A111AA", Vehicle.CAR, datetime(2026, 12, 1, 12, 0))
    receipt = Receipt(ticket, datetime(2026, 12, 1, 14, 0), 200)

    storage.save(receipt)
    storage.save(receipt)

    line = "A111AA;car;2026-12-01 12:00:00;2026-12-01 14:00:00;200\n"
    assert path.read_text(encoding="utf-8") == line * 2
