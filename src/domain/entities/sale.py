from dataclasses import dataclass
from datetime import datetime

from src.domain.value_objects.vending_machine_id import VMId


@dataclass(frozen=True, slots=True, kw_only=True)
class Sale:
    vm_name: str
    vm_id: VMId
    price: float
    timestamp: datetime
