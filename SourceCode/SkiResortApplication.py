"""
Paullenne Matthews 
CSC6302
December 4, 2026

Application Layer for the Ski Resort application.

"""

from getpass import getpass
from SkiResortDAL import SkiResortDAL
from SkiResortBusinessLogic import SkiResortBusinessLogic


class SkiResortApplication:
    def __init__(self) -> None:
        self.dal = SkiResortDAL()
        self.business_logic = SkiResortBusinessLogic(self.dal)

    def run(self) -> None:
        print("=== Ski Resort Application ===")
        self.connect_to_database()

        if not self.dal.is_connected():
            print("The application cannot continue without a database connection.")
            return

        try:
            self.show_menu()
        finally:
            self.dal.close()
            print("Database connection closed.")

    def connect_to_database(self) -> None:
        """Prompt for credentials and ask the DAL to connect."""
        print("\nDatabase connection")
        host = input("MySQL host [localhost]: ").strip() or "localhost"
        port_text = input("MySQL port [3306]: ").strip() or "3306"
        database = input("Database name: ").strip()
        username = input("Database username: ").strip()
        password = getpass("Database password: ")

        try:
            connected = self.dal.connect(
                host=host,
                port=int(port_text),
                database=database,
                username=username,
                password=password
            )
            print("Database connection successful." if connected
                  else "Could not connect to the database.")
        except ValueError:
            print("Port must be a number.")

    def show_menu(self) -> None:
        while True:
            print("""
1. Add a trail (manager)
2. Sell season passes to a group
3. Sell single tickets to a group
4. Generate pass and ticket sales report
5. Generate daily snow report
0. Exit
""")
            choice = input("Select a workflow: ").strip()

            try:
                if choice == "1":
                    self.add_trail_screen()
                elif choice == "2":
                    self.sell_season_pass_screen()
                elif choice == "3":
                    self.sell_single_ticket_screen()
                elif choice == "4":
                    self.sales_report_screen()
                elif choice == "5":
                    self.snow_report_screen()
                elif choice == "0":
                    break
                else:
                    print("Please choose a listed option.")
            except (ValueError, RuntimeError, Exception) as error:
                print(f"Workflow could not be completed: {error}")

    def add_trail_screen(self) -> None:
        data = {
            "trail_name": input("Trail name: ").strip(),
            "difficulty": input("Difficulty: ").strip(),
            "status": input("Trail status: ").strip()
        }
        result = self.business_logic.add_trail(data)
        print("Trail workflow submitted.", result)

    def sell_season_pass_screen(self) -> None:
        customer_ids = self._read_customer_ids()
        sale_date = input("Sale date (YYYY-MM-DD): ").strip()
        result = self.business_logic.sell_season_pass({
            "customer_ids": customer_ids,
            "sale_date": sale_date
        })
        print("Season-pass sale workflow submitted.", result)

    def sell_single_ticket_screen(self) -> None:
        customer_ids = self._read_customer_ids()
        ticket_date = input("Ticket date (YYYY-MM-DD): ").strip()
        result = self.business_logic.sell_single_tickets({
            "customer_ids": customer_ids,
            "ticket_date": ticket_date
        })
        print("Single-ticket sale workflow submitted.", result)

    def sales_report_screen(self) -> None:
        start_date = input("Report start date (YYYY-MM-DD): ").strip()
        end_date = input("Report end date (YYYY-MM-DD): ").strip()
        result = self.business_logic.generate_sales_report({
            "start_date": start_date,
            "end_date": end_date
        })
        print("Sales report data retrieved:")
        print(result)
        print("TODO: Format the report as a chart and export it for PowerPoint.")

    def snow_report_screen(self) -> None:
        report_date = input("Report date (YYYY-MM-DD): ").strip()
        result = self.business_logic.generate_daily_snow_report(report_date)
        print("Daily snow report data retrieved:")
        print(result)
        print("TODO: Format the open-trail status as a visual report and export it.")

    @staticmethod
    def _read_customer_ids() -> list:
        raw = input("Customer IDs (comma-separated): ").strip()
        return [value.strip() for value in raw.split(",") if value.strip()]


if __name__ == "__main__":
    SkiResortApplication().run()
