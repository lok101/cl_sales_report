from dataclasses import dataclass
from datetime import datetime

from beartype import beartype

from src.domain.entities.sale import Sale
from src.domain.entities.vending_machine import VendingMachine
from src.domain.ports.get_sales_port import GetSalesPort
from src.domain.ports.get_vending_machines_port import GetVendingMachinesPort
from src.domain.ports.save_report_port import SaveReportPort
from src.domain.value_objects.vending_machine_id import VMId
from src.domain.value_objects.vending_machine_kit_id import VMKitId


@beartype
@dataclass(frozen=True, slots=True, kw_only=True)
class CreateSalesReportUseCase:
    get_sales_port: GetSalesPort
    get_vending_machines_port: GetVendingMachinesPort
    save_report_port: SaveReportPort

    async def execute(self, from_date: datetime, to_date: datetime):
        vending_machines: list[VendingMachine] = await self.get_vending_machines_port.get_all()
        vm_id_mapper: dict[VMKitId, VMId] = self._build_vm_id_mapper(vending_machines)
        machine_ids: set[VMId] = set([vm.id for vm in vending_machines])


        sales: list[Sale] = await self.get_sales_port.get_all(
            from_date=from_date,
            to_date=to_date,
            vm_id_mapper=vm_id_mapper
        )
        self.save_report_port.save(machine_ids=machine_ids, sales=sales)

    @staticmethod
    def _build_vm_id_mapper(vending_machines: list[VendingMachine]) -> dict[VMKitId, VMId]:
        return {vm.kit_id: vm.id for vm in vending_machines}
