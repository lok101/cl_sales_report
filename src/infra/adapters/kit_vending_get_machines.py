from dataclasses import dataclass

from beartype import beartype
from kit_api import KitVendingAPIClient, VendingMachineModel

from src.domain.entities.vending_machine import VendingMachine
from src.domain.ports.get_vending_machines_port import GetVendingMachinesPort
from src.domain.value_objects.vending_machine_id import VMId
from src.domain.value_objects.vending_machine_kit_id import VMKitId
from src_old.infrastructure.ex_api.models.vending_machine import VendingMachinesCollection

@beartype
@dataclass(frozen=True, slots=True, kw_only=True)
class GetMachinesKitVendingAdapter(GetVendingMachinesPort):
    kit_api_client: KitVendingAPIClient

    async def get_all(self) -> list[VendingMachine]:
        res: list[VendingMachine] = []
        machine_collection: VendingMachinesCollection = await self.kit_api_client.get_vending_machines()

        for model in machine_collection.get_all():
            vending_machine = self._map_to_domain(model)

            if vending_machine is None:
                print(f"Для аппарата \"{model.name}\" не был получен номер.")
                continue

            res.append(vending_machine)

        return res

    @staticmethod
    def _map_to_domain(model: VendingMachineModel) -> VendingMachine | None:
        if model.number is None:
            return None

        machine_id: VMId = VMId(model.number)
        kit_id: VMKitId = VMKitId(model.id)
        name: str = model.name

        return VendingMachine(
            id=machine_id,
            kit_id=kit_id,
            name=name,
        )
