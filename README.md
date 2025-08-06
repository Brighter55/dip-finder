# Dip Finder

## Features
- retrieves data from *Yahoo Finance* via *yfinance*
- calculates Simple Moving Average of each company
- calculates the percentage difference between each company's current price and its SMA.
- generates a comparison bar graph that help spot the dip

## Description
Dip Finder is a program I created to help me, an investor, find the dips of the companies by generating a comparison graph, so I could buy them at a "discounted" price.


## Overview of the program
To have the data that I need for my program to generate the graph, I use *yfinance* to extract the data (companies' closing prices) from *Yahoo Finance*. Following that, Dip Finder uses the closing prices of each company to find their Simple Moving Average (SMA) over short-term, mid-term, or long-term period. Once it acquires the SMA of companies, the program will compare the SMA to the companies' current price to find the differences, as well as turning it to percentage format. Lastly, I pick *Plotly* to visulize and turn my data into a graph.

## Code Walkthrough:
+ `tickers = get_tickers()`: `get_tickers()`will ask the user for tickers (case-insensitively) and store and return it as a list, e.g., ["MSFT, AAPL, . . ."]
+ `period = get_period()`: `get_period()` will ask the user to pick and decide if they want the graph to be over **long-term** (200 days), **mid-term** (100 days), or **short-term** (20 days) and will return as days, e.g., "100d"
+ `stocks = yf.Tickers(tickers)`: sets up (initializes multiple tickers) for *yfinance*
+ `closing_prices = get_closing_prices(stocks, tickers, period)`: `get_closing_prices()` function, like its name, returns closing prices of each company over certain **period** as a dictionary, which has companies (*tickers*) as keys and closing prices in a list as value, e.g., {"MSFT": [400.12, 405, . . .]}
+ `SMA = calculate_SMA(closing_prices, period)`: `calculate_SMA()` calculates Simple Moving Average (**SMA**) of each company and returns it as a dictionary, which has companies as keys and SMA as values, e.g., {"MSFT": 400}
+ `percentage_difference = calculate_percentage_difference(SMA, stocks)`: `calculate_percentage_difference()` finds the current price of the company and compares to its **SMA** and calculates the difference, as well as turning it to percentage format. And lastly, the function will return the percentage difference of each company as a dictionary, which has companies as keys and their percentage differences as values, e.g., {"MSFT": -9.25}
+ `create_graph(percentage_difference, period)`: will use *plotly* to  generate a bar graph, representing companies' **percentage_difference** to their expected SMA over certain **period**, which in conclusion, helps you identify the dips across companies.
