
import pyodbc
from contextlib import contextmanager


SERVER = r"localhost\SQLEXPRESS"
DATABASE = "Hexaware"
DRIVER = "{ODBC Driver 18 for SQL Server}"


@contextmanager
def get_connection():

    connection = None

    try:
        connection = pyodbc.connect(
            f"""
            DRIVER={DRIVER};
            SERVER={SERVER};
            DATABASE={DATABASE};
            Trusted_Connection=yes;
            TrustServerCertificate=yes;
            """,
            timeout=10
        )
        print('success')
        yield connection

    except pyodbc.Error:
        raise

    finally:
        if connection is not None:
            connection.close()
