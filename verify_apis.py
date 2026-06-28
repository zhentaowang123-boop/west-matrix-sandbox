import os
import json
import requests
import yfinance as yf
from dotenv import load_dotenv

load_dotenv()

FRED_API_KEY = os.getenv("FRED_API_KEY")
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")


def test_fred():
    url = "https://api.stlouisfed.org/fred/series/observations"
    params = {
        "series_id": "GDP",
        "api_key": FRED_API_KEY,
        "file_type": "json",
        "limit": 1,
        "sort_order": "desc"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    latest = data["observations"][0]

    return {
        "source": "FRED",
        "series": "GDP",
        "date": latest["date"],
        "value": latest["value"]
    }


def test_yahoo_finance():
    ticker = yf.Ticker("AAPL")
    history = ticker.history(period="1mo", interval="1d", auto_adjust=False)

    history = history.dropna(subset=["Close"])

    if history.empty:
        raise ValueError("No Yahoo Finance price data returned for AAPL")

    latest = history.tail(1)
    latest_date = latest.index[0].strftime("%Y-%m-%d")

    return {
        "source": "Yahoo Finance",
        "ticker": "AAPL",
        "date": latest_date,
        "latest_close": float(latest["Close"].iloc[0])
    }


def test_alpha_vantage():
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": "IBM",
        "apikey": ALPHA_VANTAGE_API_KEY
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    latest_date = list(data["Time Series (Daily)"].keys())[0]
    latest_data = data["Time Series (Daily)"][latest_date]

    return {
        "source": "Alpha Vantage",
        "symbol": "IBM",
        "date": latest_date,
        "close": latest_data["4. close"]
    }


if __name__ == "__main__":
    result = {
        "fred": test_fred(),
        "yahoo_finance": test_yahoo_finance(),
        "alpha_vantage": test_alpha_vantage(),
        "status": "success"
    }

    print(json.dumps(result, indent=2, allow_nan=False))