#program that asks user for stock tickers and then uses those tickers to create a graph representing the SMA average over n days.
import yfinance as yf
import plotly.express as px

def main():
    tickers = get_tickers() #return ["MSFT", "AAPL", "GOOG"]
    period = get_period() #return 1mo, 5mo, 10mo
    stocks = yf.Tickers(tickers)
    closing_prices = get_closing_prices(stocks, tickers, period) #return {"MSFT": [prices . . . ]}
    SMA = calculate_SMA(closing_prices, period) #return {"MSFT" : SMA, "AAPL": SMA}
    percentage_difference = calculate_percentage_difference(SMA, stocks) #return {"MSFT": -9, "AAPL": -1 . . .}
    create_graph(percentage_difference, period)


def get_tickers():
    tickers = set()
    while True:
        get_ticker = input("Ticker: ").strip().upper()

        if get_ticker == "":
            tickers = list(tickers)
            return tickers

        tickers.add(get_ticker)

def get_period():
    list_of_period = {"mid-term": "100d", "short-term": "20d","long-term": "200d"}
    while True:
        get_period = input("Simple Moving Average over (short-term, mid-term, long-term) ")

        if get_period not in list_of_period:
            continue
        else:
            return list_of_period[get_period]




def get_closing_prices(stocks, tickers, period): #stocks = yf.Tickers(['MSFT', 'AAPL', 'GOOG']) | tickers = ['MSFT', 'AAPL', 'GOOG']
    closing_prices = {}
    for company in tickers:
        data = stocks.history(period = period)["Close"][company]
        company_prices = []
        for price in data:
            company_prices.append(price)
        closing_prices[company] = company_prices
    return closing_prices


"""return a dict of SMA for each company"""
def calculate_SMA(closing_prices, period): #{"MSFT": [prices . . . ]}
    #SMA = sum of closing_prices/days
    companies_SMA = {}
    for company in closing_prices:
        companies_SMA[company] = sum(closing_prices[company]) / int(period.replace("d", ""))
    return companies_SMA
"""return a dict of percentage differences for each company"""
def calculate_percentage_difference(SMA, stocks): #SMA = {"MSFT" : SMA, "AAPL": SMA}
    #Percentage Difference = ((cerrent price - SMA)/ SMA) * day
    companies_percentage_difference = {}
    for company in SMA:
        percentage_difference = ((stocks.tickers[company].info["currentPrice"] - SMA[company]) / SMA[company]) * 100
        companies_percentage_difference[company] = round(percentage_difference, 2)
    return companies_percentage_difference

def create_graph(percentage_difference, period):
    """Find the largest magnitude"""
    max_range = max(max(list(percentage_difference.values())), abs(min(list(percentage_difference.values()))))
    data = {"stocks": list(percentage_difference.keys()), f"price relative to {period} SMA": list(percentage_difference.values())}
    fig = px.bar(data, x = "stocks", y = f"price relative to {period} SMA", title = f"{period} Simple Moving Average (SMA)",
                color = list(percentage_difference.values()),
                color_continuous_scale = [(0, "#DA1212"), (0.5, "#EEEEEE"), (1, "#041562")],
                range_color = [-max_range, max_range])
    fig.show()


if __name__ == "__main__":
    main()
