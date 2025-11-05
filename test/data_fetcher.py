import yfinance as yf
import pandas as pd

def fetch_data(ticker="AAAPL", period="1d", interval="1m"):
    data = yf.download(tickers=ticker, period=period, interval=interval)
    data.reset_index(inplace=True)
    print(f"Fetched {len(data)} records for {ticker}")
    return data

if __name__ == "__main__":

    df=fetch_data("KALYANKJIL.NS","1mo","1d")
    df.to_csv("kalyanJewellers.csv", index=False)
    print(df.head())