import os
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from beartype import beartype
from openpyxl.workbook import Workbook

from src.domain.entities.sale import Sale
from src.domain.ports.save_report_port import SaveReportPort
from src.domain.value_objects.vending_machine_id import VMId


@beartype
@dataclass(frozen=True, slots=True, kw_only=True)
class SaveReportToExcell(SaveReportPort):
    base_dir: Path

    def save(self, machine_ids: set[VMId], sales: list[Sale]) -> None:
        sales_map: dict[VMId, list[Sale]] = self._build_sales_map(sales)

        data: list[tuple[int, int]] = []

        for machine_id in machine_ids:
            machine_sales: list[Sale] = sales_map.get(machine_id, [])
            sales_sum: int = int(sum([sale.price for sale in machine_sales]))
            data.append((machine_id.value, sales_sum))

        self._save_to_excell(data)

    def _save_to_excell(self, data: list[tuple[int, int]]) -> None:
        os.makedirs(self.base_dir, exist_ok=True)

        file_name = "report.xlsx"
        file_path = self.base_dir / file_name

        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = "Напитки"

        for row_data in data:
            worksheet.append(row_data)

        workbook.save(file_path)

        print(f'Сохранён файл: "{file_name}"')

    @staticmethod
    def _build_sales_map(sales: list[Sale]) -> dict[VMId, list[Sale]]:
        res: dict[VMId, list[Sale]] = defaultdict(list)

        for sale in sales:
            res[sale.vm_id].append(sale)

        return res
