"""Test-only stubs so business-logic tests do not require database drivers."""
import sys
import types

mysql_module = types.ModuleType("mysql")
connector_module = types.ModuleType("mysql.connector")

class _ConnectorError(Exception):
    pass

connector_module.Error = _ConnectorError
mysql_module.connector = connector_module
sys.modules.setdefault("mysql", mysql_module)
sys.modules.setdefault("mysql.connector", connector_module)
sys.modules.setdefault("pyodbc", types.ModuleType("pyodbc"))
