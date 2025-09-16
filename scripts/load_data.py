import os
import glob
import psycopg2
import pandas as pd

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def load_to_postgres(df, table_name, conn_params):
    """
    Load csv imported as pandas into a PostgreSQL table.

    Parameters:
    - df: pandas DataFrame to load
    - table_name: Name of the target table in PostgreSQL
    - conn_params: Dictionary with connection parameters
      (host, database, user, password)
    """

    # Establish a connection to the PostgreSQL database
    conn = psycopg2.connect(**conn_params)
    cursor = conn.cursor()

    # Create schema if not exists
    cursor.execute("CREATE SCHEMA IF NOT EXISTS raw;")

    # Create table if it doesn't exist
    create_table_query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        coin_id VARCHAR(50) NOT NULL,
        datetime TIMESTAMP NOT NULL,
        price FLOAT
    );
    """
    cursor.execute(create_table_query)
    conn.commit()

    # Insert data into the table
    for index, row in df.iterrows():
        insert_query = f"""
        INSERT INTO {table_name} (coin_id, datetime, price)
        VALUES (%s, %s, %s)
        """
        cursor.execute(insert_query, (row["coin_id"], row["datetime"], row["price"]))

    # Commit the transaction and close the connection
    conn.commit()
    cursor.close()
    conn.close()


def run_loader():

    HOST = os.getenv("POSTGRES_HOST", "postgres")
    DATABASE = os.getenv("POSTGRES_DB", "crypto_db")

    USER = os.getenv("POSTGRES_USER", "postgres")
    PASSWORD = os.getenv("POSTGRES_PASSWORD")
    table_name = os.getenv("RAW_POSTGRESDB_TABLE_NAME", "raw.crypto_prices")
    PORT = os.getenv("POSTGRES_PORT", "5432")

    conn_params = {
        "host": HOST,
        "database": DATABASE,
        "user": USER,
        "password": PASSWORD,
        "port": PORT,
    }

    folder = "./data"
    # Get all CSV files in the folder
    files = glob.glob(os.path.join(folder, "*.csv"))
    # Pick the file with the latest modified time
    latest_file = max(files, key=os.path.getmtime)

    df = pd.read_csv(latest_file)

    if df.empty:
        raise ValueError("CSV is empty — aborting pipeline")
    required_cols = {"coin_id", "datetime", "price"}
    if not required_cols.issubset(df.columns):
        raise ValueError("Missing required columns")

    load_to_postgres(df, table_name, conn_params)


if __name__ == "__main__":
    run_loader()
