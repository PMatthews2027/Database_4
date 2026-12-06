SKI RESORT APPLICATION - UNIT TESTS

These tests cover the five workflows in SkiResortBusinessLogic:
1. Add a trail
2. Sell season passes
3. Sell single tickets
4. Generate a sales report
5. Generate a daily snow report

Each test file includes positive, negative, and fuzz-style tests.

HOW TO RUN
1. Open a terminal in the SourceCode folder.
2. Make sure the application files are in this folder:
   SkiResortApplication.py
   SkiResortBusinessLogic.py
   SkiResortDAL.py
3. Run:
   python -m unittest discover -s TestFolder -p "test_*.py" -v

DATABASE
The tests use unittest.mock.Mock for the data access layer. They do not connect
to MySQL or modify the database. test_support.py supplies test-only import stubs
for database drivers so the mocked tests can run without installing those drivers.

IMPORTANT IMPLEMENTATION NOTES
- SkiResortBusinessLogic currently calls dal.call_procedure with only a tuple.
  SkiResortDAL.call_procedure expects a procedure name and an arguments tuple.
  The actual stored-procedure names are not supplied in these source files.
  Update the business-logic calls with the correct stored-procedure names and
  argument signatures from Programming Assignment 05 before testing database
  integration.
- The current business logic checks that date values are present but does not
  validate date formats or date order. Some fuzz tests document this behavior;
  they are not proof that malformed dates are valid for the database.
- These are unit tests of the business-logic layer using a mocked DAL. They do
  not test the interactive screens or a live MySQL connection.
