import os

# from coingecko_sdk import Coingecko
from pycoingecko import CoinGeckoAPI
from dotenv import load_dotenv
from datetime import datetime

import pandas as pd

# Load environment variables from .env file
load_dotenv()


def fetch_crypto_data():

    # Resolve project root relative to this file
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(project_root, "data")
    # Ensure data folder exists
    os.makedirs(data_dir, exist_ok=True)

    client = CoinGeckoAPI(demo_api_key=os.environ.get("COINGECKO_DEMO_API_KEY"))
    # cg = CoinGeckoAPI(api_key='YOUR_PRO_API_KEY') # For pro API key usage

    # A dictionary to store the dataframes for each coin
    all_dfs = []

    coin_ids = ["bitcoin", "ethereum", "cardano", "solana"]
    vs_currency = "usd"
    days = 15  # Last 2 days

    for coin_id in coin_ids:

        try:
            chart_data = client.get_coin_market_chart_by_id(
                id=coin_id,
                vs_currency=vs_currency,
                days=days,
            )

            # The 'prices' key contains a list of [timestamp, price] pairs
            prices = chart_data["prices"]

            # Create a pandas DataFrame for better data handling
            df = pd.DataFrame(prices, columns=["timestamp", "price"])

            # Convert the timestamp from milliseconds to a readable datetime
            # format
            df["datetime"] = pd.to_datetime(df["timestamp"], unit="ms")

            # Drop the original timestamp column and reorder columns
            df = df.drop(columns=["timestamp"])

            df = df.assign(coin_id=coin_id)

            df = df[["coin_id", "datetime", "price"]]

            all_dfs.append(df)

            print(
                f"Successfully fetched {len(df)} \
                    hourly price points for "
                f"{coin_id}."
            )

        except Exception as e:
            print(f"Error fetching data for {coin_id}: {e}")

    all_coins_data = pd.concat(all_dfs, ignore_index=True)

    # Add timestamp to filename (YYYYMMDD_HHMMSS)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(data_dir, f"crypto_prices_{timestamp}.csv")

    all_coins_data.to_csv(filename, index=False)
    print(f"Saved {len(df)} rows to {filename}")


if __name__ == "__main__":
    fetch_crypto_data()
