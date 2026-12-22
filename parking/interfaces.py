"""Интерфейсы внешних зависимостей: часы и хранилище чеков."""

from abc import ABC, abstractmethod
from datetime import datetime

from parking.models import Receipt


class Clock(ABC):
    @abstractmethod
    def now(self) -> datetime:
        """Возвращает текущее время."""


class ReceiptStorage(ABC):
    @abstractmethod
    def save(self, receipt: Receipt) -> None:
        """Сохраняет чек, при сбое бросает OSError."""
