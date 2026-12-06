# Phase 4 Database Application


**Course:** CSC6302 – Database Principles  
**Project version:** v1.2.0.0
**Author:** Paullenne Matthews


## Project Overview

This is the final phase of the Ski Resort application for CSC6302. The
application is being developed in Python and connects to the Ski Resort
MySQL database.

The project uses three layers:

-   Application Layer: communicates with the user and presents the
    application menu.
-   Business Logic Layer: handles the application workflows and
    validates required inputs.
-   Data Access Layer (DAL): communicates with the MySQL database.

## Application Workflows

The application is designed to support the following five workflows:

1.  Add a new ski trail with its details.
2.  Sell season passes to a group of customers.
3.  Sell single tickets to a group of customers.
4.  Generate a visual report of all-inclusive pass and ticket sales for
    stakeholders.
5.  Generate a daily snow report showing currently open trails.

## Project Structure

``` text
YourRepository/
├── SourceCode/
│   ├── SkiResortApplication.py
│   ├── SkiResortBusinessLogic.py
│   ├── SkiResortDAL.py
│   └── TestFolder/
│       ├── test_add_trail.py
│       ├── test_season_pass.py
│       ├── test_single_ticket.py
│       ├── test_sales_report.py
│       ├── test_snow_report.py
│       └── README.txt
├── DesignDocuments/
│   ├── ActivityDiagrams/
│   ├── ClassDiagrams/
│   └── SequenceDiagrams/
└── README.md
```

## Development Environment

Fill in the exact versions used to develop and run this project. These
details are required so the application can be verified.

-   Operating System and version: \[version 1.0.0.0\]
-   Python version: \[version 1.1.0.0\]
-   MySQL Connector/Python version: \[version 1.1.1)\]
-   MySQL Server version: \[version 1.2.0.0\]

## Requirements

Install the MySQL Connector/Python package:

``` bash
python -m pip install mysql-connector-python
```

The project source also imports `pyodbc`. If it is required by the final
implementation, install it in the development environment:

``` bash
python -m pip install pyodbc
```

## Running the Application

1.  Make sure the MySQL server is running.
2.  Confirm that the Ski Resort database has been created and populated.
3.  Confirm that the required stored procedures and functions exist.
4.  Install the Python dependencies.
5.  Open a terminal in the `SourceCode` directory.
6.  Run the application:

``` bash
python SkiResortApplication.py
```

7.  Follow the prompts in the application.

## Unit Testing

The `TestFolder` contains unit tests for the five application workflows.
The tests use a mocked data access layer and do not make changes to the
live MySQL database.

Run the tests from the `SourceCode` directory:

``` bash
python -m unittest discover -s TestFolder -p "test_*.py" -v
```

The tests include positive, negative, and fuzz-style test cases.

## Design Documents

The `DesignDocuments` folder contains the UML diagrams created for
Practice 06:

-   Five activity diagrams, one for each workflow.
-   Three class diagrams for `SkiResortApplication`,
    `SkiResortBusinessLogic`, and `SkiResortDAL`.
-   Five sequence diagrams, one for each workflow.

## Important Implementation Notes

-   The application must use the correct stored procedure names and
    parameter lists from the Ski Resort database.
-   The data access layer should be the only layer that communicates
    directly with MySQL.
-   The application layer should be the only layer that communicates
    directly with the user.
-   The sales report and daily snow report workflows must produce the
    requested visual exports.
-   Update the Development Environment section with the exact versions
    from the computer used to run and verify the project.
