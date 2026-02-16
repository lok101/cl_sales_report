from abc import ABC, abstractmethod

from src.domain.entities.sale import Sale
from src.domain.value_objects.vending_machine_id import VMId


class SaveReportPort(ABC):
    @abstractmethod
    def save(self, machine_ids: set[VMId], sales: list[Sale]) -> None: pass
