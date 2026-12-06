"""
Paullenne Matthews 
CSC6302
December 4, 2026

Data Access Layer for the Ski Resort application.
"""

from typing import Any, Iterable, Optional
import mysql.connector
from mysql.connector import Error
import pyodbc 


class SkiResortDAL:
    def __init__(self) -> None:
        self.connection = None

    def connect(self, host: str, database: str, username: str, password: str,
                port: int = 3306) -> bool:
        """Connect to MySQL. Returns True when the connection succeeds."""
        try:
            self.connection = mysql.connector.connect(
                host="localhost:3306",
                database="skiresortdb",
                user="skipro",
                password="Snowspeed245!"
            )
            return bool(self.connection.is_connected())
        except Error as error:
            print(f"Database connection failed: {error}")
            self.connection = None
            return False

    def is_connected(self) -> bool:
        return self.connection is not None and self.connection.is_connected()

    def execute_query(self, sql: str, parameters: Optional[Iterable[Any]] = None):
        
        if not self.is_connected():
            raise RuntimeError("Database is not connected.")

        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, parameters or ())
            return cursor.fetchall()
        finally:
            cursor.close()

    def execute_non_query(self, sql: str, parameters: Optional[Iterable[Any]] = None) -> int:
        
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
        
        if not self.is_connected():
            raise RuntimeError("Database is not connected.")

        cursor = self.connection.cursor(dictionary=True)
        try:
            results = []
            for result in cursor.callproc(procedure_name, arguments):
                pass  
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
