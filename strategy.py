import yfinance as yf
import pandas_ta as ta

def get_signal(tf):
    data = yf.download("GC=F", interval=tf, period="1d")
    if len(data) < 200:
        return None

    data["ema50"] = ta.ema(data["Close"], 50)
    data["ema200"] = ta.ema(data["Close"], 200)
    data["rsi"] = ta.rsi(data["Close"], 14)

    last = data.iloc[-1]

    if last["ema50"] > last["ema200"] and last["rsi"] > 55:
        return "BUY", last["Close"]
    elif last["ema50"] < last["ema200"] and last["rsi"] < 45:
        return "SELL", last["Close"]
    else:
        return "WAIT", last["Close"]