"""Рабочие реализации интерфейсов: системные часы и текстовый файл."""

from datetime import datetime
from pathlib import Path

from parking.interfaces import Clock, ReceiptStorage
from parking.models import Receipt


class SystemClock(Clock):
    def now(self) -> datetime:
        return datetime.now()


class FileReceiptStorage(ReceiptStorage):
    def __init__(self, path: Path):
        self._path = path

    def save(self, receipt: Receipt) -> None:
        ticket = receipt.ticket
        with open(self._path, "a", encoding="utf-8") as file:
            file.write(
                f"{ticket.plate};{ticket.vehicle.value};"
                f"{ticket.start};{receipt.end};{receipt.total}\n"
            )
