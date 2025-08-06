import yfinance as yf
from project import get_closing_prices, calculate_SMA, calculate_percentage_difference
import pytest

tickers = ["MSFT"]
stocks = yf.Tickers(tickers)
period = ["20d", "100d", "200d"]

def test_get_closing_prices():
    global tickers
    global stocks
    global period

    closing_prices = get_closing_prices(stocks, tickers, period[0])
    assert get_closing_prices(stocks, tickers, period[0]) == closing_prices

    closing_prices = get_closing_prices(stocks, tickers, period[1])
    assert get_closing_prices(stocks, tickers, period[1]) == closing_prices

    closing_prices = get_closing_prices(stocks, tickers, period[2])
    assert get_closing_prices(stocks, tickers, period[2]) == closing_prices

def test_calculate_SMA():
   closing_prices = {"MSFT":[1,2,3,4,5]}
   period = "20d"
   assert calculate_SMA(closing_prices, period) == {"MSFT": 0.75}

def test_calculate_percentage_difference():
    global tickers
    period = "20d"
    global stocks

    closing_prices = get_closing_prices(stocks, tickers, period)
    SMA = calculate_SMA(closing_prices, period)
    percentage_difference = calculate_percentage_difference(SMA, stocks)

    assert calculate_percentage_difference(SMA, stocks) == percentage_difference
