from dataclasses import dataclass
from datetime import datetime

from beartype import beartype
from kit_api import KitVendingAPIClient, SalesCollection, SaleModel

from src.domain.entities.sale import Sale
from src.domain.ports.get_sales_port import GetSalesPort
from src.domain.value_objects.vending_machine_id import VMId
from src.domain.value_objects.vending_machine_kit_id import VMKitId


@beartype
@dataclass(frozen=True, slots=True, kw_only=True)
class GetSalesKitVendingAdapter(GetSalesPort):
    kit_api_client: KitVendingAPIClient

    async def get_all(self, from_date: datetime, to_date: datetime, vm_id_mapper: dict[VMKitId, VMId]) -> list[Sale]:
        res: list[Sale] = []

        sales_collection: SalesCollection = await self.kit_api_client.get_sales(from_date, to_date)

        for model in sales_collection.get_all():
            sale: Sale = self._map_to_domain(model, vm_id_mapper)
            res.append(sale)

        return res

    @staticmethod
    def _map_to_domain(model: SaleModel, vm_id_mapper: dict[VMKitId, VMId]) -> Sale:

        vm_id: VMId | None = vm_id_mapper.get(VMKitId(model.vending_machine_id))

        if vm_id is None:
            raise Exception(f"Vending Machine {model.vending_machine_id} not found.")

        return Sale(
            vm_name=model.vending_machine_name,
            vm_id=vm_id,
            price=model.price,
            timestamp=model.timestamp,
        )
