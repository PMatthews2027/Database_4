"""
Paullenne Matthews 
CSC6302
December 4, 2026
Data Access Layer for the Ski Resort application.

This class is the only layer that communicates with MySQL.
Install the connector with: python -m pip install mysql-connector-python

IMPORTANT:
Replace the placeholder stored-procedure names and parameter lists with the
exact names/signatures from Programming Assignment 05 and your MySQL database.
"""

from typing import Any, Iterable, Optional
import mysql.connector
from mysql.connector import Error


class SkiResortDAL:
    def __init__(self) -> None:
        self.connection = None

    def connect(self, host: str, database: str, username: str, password: str,
                port: int = 3306) -> bool:
        """Connect to MySQL. Returns True when the connection succeeds."""
        try:
            self.connection = mysql.connector.connect(
                host=host,
                port=port,
                database=database,
                user=username,
                password=password
            )
            return bool(self.connection.is_connected())
        except Error as error:
            print(f"Database connection failed: {error}")
            self.connection = None
            return False

    def is_connected(self) -> bool:
        return self.connection is not None and self.connection.is_connected()

    def execute_query(self, sql: str, parameters: Optional[Iterable[Any]] = None):
        """Run a parameterized SELECT query and return all rows."""
        if not self.is_connected():
            raise RuntimeError("Database is not connected.")

        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, parameters or ())
            return cursor.fetchall()
        finally:
            cursor.close()

    def execute_non_query(self, sql: str, parameters: Optional[Iterable[Any]] = None) -> int:
        """Run an INSERT, UPDATE, or DELETE statement and commit it."""
        if not self.is_connected():
            raise RuntimeError("Database is not connected.")

        cursor = self.connection.cursor()
        try:
            cursor.execute(sql, parameters or ())
            self.connection.commit()
            return cursor.rowcount
        except Error:
            self.connection.rollback()
            raise
        finally:
            cursor.close()

    def call_procedure(self, procedure_name: str, arguments: tuple = ()):
        """
        Call a stored procedure and collect rows from any result sets.

        Pass the procedure name and arguments required by your actual database.
        """
        if not self.is_connected():
            raise RuntimeError("Database is not connected.")

        cursor = self.connection.cursor(dictionary=True)
        try:
            results = []
            for result in cursor.callproc(procedure_name, arguments):
                pass  # callproc returns procedure argument values
            for result_set in cursor.stored_results():
                results.append(result_set.fetchall())
            self.connection.commit()
            return results
        except Error:
            self.connection.rollback()
            raise
        finally:
            cursor.close()

    def close(self) -> None:
        if self.connection is not None and self.connection.is_connected():
            self.connection.close()
        self.connection = None
