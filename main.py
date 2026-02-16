
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from src_old.application.sales_report_service import SalesReportService
from src_old.application.save_sales_report_case import SaveSalesReportToExcell
from src_old.application.sync_service import SyncDataService
from src_old.application.vending_machine_repository import VendingMachineRepository
from src_old.domain.sale_repository import SaleRepository
from src_old.infrastructure.ex_api.kit_vending_api_client import KitVendingAPI
from src_old.infrastructure.save_report_to_excell import SaveReportToExcell

load_dotenv()
_report_dir = Path("reports")


def main():
    login = os.getenv("KIT_API_LOGIN")
    password = os.getenv("KIT_API_PASSWORD")
    company_id = os.getenv("KIT_API_COMPANY_ID")

    api = KitVendingAPI(login, password, company_id)
    vending_machines_repository = VendingMachineRepository()
    sales_repository = SaleRepository()

    sync_service = SyncDataService(
        kit_api=api,
        sale_repository=sales_repository,
        vending_machine_repository=vending_machines_repository
    )

    report_saver = SaveReportToExcell(_report_dir)
    sales_report_service = SalesReportService(sales_repository=sales_repository)
    create_report_case = SaveSalesReportToExcell(
        sales_report_service=sales_report_service,
        vending_machine_repository=vending_machines_repository,
        report_saver=report_saver,
    )


    from_date = datetime(2026, 1, 2, 00, 00, 00)
    to_date = datetime(2026, 1, 8, 23, 59, 59)

    sync_service.sync_data()
    create_report_case.execute(from_date=from_date, to_date=to_date)
    pass


if __name__ == "__main__":
    main()
