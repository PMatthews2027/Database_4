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
        """Validate trail information, then call the trail-creation procedure."""
        required = ("trail_name", "difficulty", "status")
        self._require_fields(trail_data, required)

        # TODO: Replace procedure name and argument order with your PA05 procedure.
        return self.dal.call_procedure(
            "REPLACE_WITH_ADD_TRAIL_PROCEDURE",
            (
                trail_data["trail_name"],
                trail_data["difficulty"],
                trail_data["status"]
            )
        )

    def sell_season_pass(self, sale_data: Dict[str, Any]):
        """Validate a group season-pass sale, then call the correct procedure."""
        required = ("customer_ids", "sale_date")
        self._require_fields(sale_data, required)
        if not sale_data["customer_ids"]:
            raise ValueError("At least one customer is required.")

        # TODO: Match the parameters to your PA05 stored procedure.
        return self.dal.call_procedure(
            "REPLACE_WITH_SEASON_PASS_SALE_PROCEDURE",
            (sale_data["customer_ids"], sale_data["sale_date"])
        )

    def sell_single_tickets(self, sale_data: Dict[str, Any]):
        """Validate a group single-ticket sale, then call the correct procedure."""
        required = ("customer_ids", "ticket_date")
        self._require_fields(sale_data, required)
        if not sale_data["customer_ids"]:
            raise ValueError("At least one customer is required.")

        # TODO: Match the parameters to your PA05 stored procedure.
        return self.dal.call_procedure(
            "REPLACE_WITH_SINGLE_TICKET_SALE_PROCEDURE",
            (sale_data["customer_ids"], sale_data["ticket_date"])
        )

    def generate_sales_report(self, report_filters: Dict[str, Any]):
        """Retrieve all-inclusive pass and ticket sales for a report."""
        required = ("start_date", "end_date")
        self._require_fields(report_filters, required)

        # TODO: Replace with the report procedure/query from your database.
        return self.dal.call_procedure(
            "REPLACE_WITH_ALL_INCLUSIVE_SALES_REPORT_PROCEDURE",
            (report_filters["start_date"], report_filters["end_date"])
        )

    def generate_daily_snow_report(self, report_date: str):
        """Retrieve trail conditions/status for the daily snow report."""
        if not report_date:
            raise ValueError("A report date is required.")

        # TODO: Replace with the report procedure/query from your database.
        return self.dal.call_procedure(
            "REPLACE_WITH_OPEN_TRAILS_REPORT_PROCEDURE",
            (report_date,)
        )

    @staticmethod
    def _require_fields(data: Dict[str, Any], fields: tuple) -> None:
        for field in fields:
            if field not in data or data[field] in (None, "", []):
                raise ValueError(f"Missing required value: {field}")
