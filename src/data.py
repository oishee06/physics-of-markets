import yfinance as yf
import pandas as pd
import numpy as np

def get_prices(ticker, start="2012-01-01"):
    df=yf.download(ticker, start=start, auto_adjust=True, progress=False)
    return df["Close"].squeeze()

def log_returns(prices):
    return np.log(prices).diff().dropna()