from abc import ABC, abstractmethod
from datetime import datetime

from src.domain.entities.sale import Sale
from src.domain.value_objects.vending_machine_id import VMId
from src.domain.value_objects.vending_machine_kit_id import VMKitId


class GetSalesPort(ABC):
    @abstractmethod
    async def get_all(self, from_date: datetime, to_date: datetime, vm_id_mapper: dict[VMKitId, VMId]) -> list[
        Sale]: pass
