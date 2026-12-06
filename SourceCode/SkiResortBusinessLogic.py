"""
Paullenne Matthews 
CSC6302
December 4, 2026

Business Logic Layer for the Ski Resort application.
"""

from typing import Any, Dict
from SkiResortDAL import SkiResortDAL


class SkiResortBusinessLogic:
    def __init__(self, dal: SkiResortDAL) -> None:
        self.dal = dal

    def add_trail(self, trail_data: Dict[str, Any]):
        required = ("trail_name", "difficulty", "status")
        self._require_fields(trail_data, required)
        return self.dal.call_procedure(
            (
                trail_data["trail_name"],
                trail_data["difficulty"],
                trail_data["status"]
            )
        )

    def sell_season_pass(self, sale_data: Dict[str, Any]):
        required = ("customer_ids", "sale_date")
        self._require_fields(sale_data, required)
        if not sale_data["customer_ids"]:
            raise ValueError("At least one customer is required.")
        return self.dal.call_procedure(
            (sale_data["customer_ids"], sale_data["sale_date"])
        )

    def sell_single_tickets(self, sale_data: Dict[str, Any]):
        required = ("customer_ids", "ticket_date")
        self._require_fields(sale_data, required)
        if not sale_data["customer_ids"]:
            raise ValueError("At least one customer is required.")
        return self.dal.call_procedure(
            (sale_data["customer_ids"], sale_data["ticket_date"])
        )

    def generate_sales_report(self, report_filters: Dict[str, Any]):
        required = ("start_date", "end_date")
        self._require_fields(report_filters, required)
        return self.dal.call_procedure(
            (report_filters["start_date"], report_filters["end_date"])
        )

    def generate_daily_snow_report(self, report_date: str):
        if not report_date:
            raise ValueError("A report date is required.")
        return self.dal.call_procedure(
            (report_date,)
        )

    @staticmethod
    def _require_fields(data: Dict[str, Any], fields: tuple) -> None:
        for field in fields:
            if field not in data or data[field] in (None, "", []):
                raise ValueError(f"Missing required value: {field}")
