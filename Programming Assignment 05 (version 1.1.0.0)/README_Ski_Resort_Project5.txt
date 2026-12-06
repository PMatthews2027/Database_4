SKI RESORT DATABASE PROJECT
CSC6302 - Database Principles
Author: Pauline Matthews

PROJECT DESCRIPTION

This project creates and manages a MySQL database for a ski resort. It stores information about customers, guardians, insurance waivers, activities, passes, individual tickets, equipment rentals, and trails.

The project includes a Python database setup script, a SQL script containing functions and stored procedures, and an EER diagram showing the database structure and relationships.

PROJECT FILES

1. module5_database_script.py

This Python script connects to MySQL using MySQL Connector/Python. It creates the ski_resort database, creates 13 tables, inserts sample records, verifies the number of records in each table, and displays customer pass information.

Before running the script, replace YOUR_MYSQL_PASSWORD with your MySQL password.

Important: The script truncates existing table data before inserting sample data. Running it again removes the current records in those tables and replaces them with the sample records in the script. Back up any data you need to keep before running it again.

2. PMatthews_Programming_Project_5_Simple.sql

This SQL script adds five functions and six stored procedures to the ski_resort database.

Functions:
- fn_all_inclusive_single_day_purchases: Counts Day Pass purchases during the current ski season.
- fn_all_inclusive_three_day_purchases: Counts Three Day Pass purchases during the current ski season.
- fn_all_inclusive_season_passes: Counts Season Pass purchases during the current ski season.
- fn_single_tickets_by_activity: Counts individual tickets sold for a selected activity during the current ski season.
- fn_is_trail_open_today: Checks whether a selected trail has an Open status.

Stored procedures:
- sp_insert_new_trail: Adds a new trail.
- sp_purchase_family_season_pass: Records season pass purchases for five customers.
- sp_purchase_family_single_tickets: Records individual activity tickets for five customers.
- sp_current_season_report: Displays current-season pass and activity ticket totals.
- sp_all_seasons_report: Displays pass and ticket totals grouped by year.
- sp_trail_report: Displays trail details and whether each trail is open.

The SQL script also includes SELECT statements and CALL statements to test the functions and reports. Example procedure calls are included as comments.

3. program5_EER Diagram.pdf

This PDF contains the EER diagram for the ski_resort database. It shows the 13 tables, their columns, primary keys, foreign keys, and relationships.

DATABASE TABLES

The database contains these 13 tables:
- customer
- guardian
- customer_guardian
- insurance_waiver
- activity
- pass_type
- customer_pass
- pass_activity
- individual_ticket
- rental_item
- rental
- trail_category
- trail

SOFTWARE REQUIREMENTS

- Python 3
- MySQL Server
- MySQL Connector/Python
- MySQL Workbench (recommended for viewing the database and EER diagram)

Install MySQL Connector/Python with:

python -m pip install mysql-connector-python

SETUP INSTRUCTIONS

1. Install MySQL Server and make sure it is running.
2. Open module5_database_script.py.
3. Replace YOUR_MYSQL_PASSWORD with your MySQL password.
4. Run the Python script:

   python module5_database_script.py

5. Check the output to confirm that the database tables were created and sample records were inserted.
6. Open MySQL Workbench and connect to your MySQL server.
7. Open PMatthews_Programming_Project_5_Simple.sql.
8. Execute the SQL script to create the functions and stored procedures.
9. Review program5_EER Diagram.pdf to see the database tables and their relationships.

RUNNING THE SQL TESTS

The SQL file includes SELECT statements to test the five functions and CALL statements to run the three report procedures.

The example calls for inserting a trail and recording family purchases are commented out. Remove the comment markers only when you want to execute those operations. Use valid customer IDs, activity IDs, and trail category IDs.

IMPORTANT NOTES

- Run the Python database setup script before running the Project 5 SQL script.
- The SQL script begins with USE ski_resort, so the database must already exist.
- The Python script replaces existing sample data when it is run again.
- The family season pass procedure selects the Adult Season Pass.
- The family single-ticket procedure inserts tickets with an Adult age group and a price of 0.
- Do not share your MySQL password or include it in a public GitHub repository.

This README describes the supplied Python database setup script, Project 5 SQL script, and EER diagram. Update it if the project files are renamed or the implementation changes.
