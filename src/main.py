import asyncio
import os
from datetime import datetime

from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from kit_api import KitVendingAPIClient
from kit_api.client import KitAPIAccount

from src.app.create_sales_report import CreateSalesReportUseCase
from src.domain.ports.get_sales_port import GetSalesPort
from src.infra.adapters.kit_vending_get_machines import GetMachinesKitVendingAdapter
from src.infra.adapters.kit_vending_get_sales import GetSalesKitVendingAdapter
from src.infra.adapters.save_report_to_excell import SaveReportToExcell

load_dotenv()
_report_dir = Path("reports")

_TZ = ZoneInfo("Asia/Yekaterinburg")

login: str = os.getenv("KIT_API_LOGIN")
password: str = os.getenv("KIT_API_PASSWORD")
company_id: int = int(os.getenv("KIT_API_COMPANY_ID"))


async def main():
    account = KitAPIAccount(
        login=login,
        password=password,
        company_id=company_id
    )

    async with KitVendingAPIClient(account=account) as kit_api_client:
        get_sales_port: GetSalesPort = GetSalesKitVendingAdapter(kit_api_client=kit_api_client)
        get_vending_machines_port = GetMachinesKitVendingAdapter(kit_api_client=kit_api_client)
        save_report_port = SaveReportToExcell(base_dir=_report_dir)

        create_report_uc: CreateSalesReportUseCase = CreateSalesReportUseCase(
            get_sales_port=get_sales_port,
            get_vending_machines_port=get_vending_machines_port,
            save_report_port=save_report_port,
        )

        from_date: datetime = datetime(2026, 2, 9, tzinfo=_TZ)
        to_date: datetime = datetime(2026, 2, 16, 23, 59, 59, tzinfo=_TZ)

        await create_report_uc.execute(from_date=from_date, to_date=to_date)


if __name__ == "__main__":
    asyncio.run(main())
