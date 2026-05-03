import yfinance as yf
import pandas_ta as ta
import pandas as pd

def get_stock_data(symbol: str):
    # Fetch 6 months of daily data
    # For Indian stocks, add ".NS" (e.g., RELIANCE.NS)
    ticker = yf.Ticker(symbol)
    df = ticker.history(period="6mo")
    
    if df.empty:
        return None

    # Calculate Technical Indicators
    # 1. RSI (Relative Strength Index) - Overbought/Oversold
    df['RSI'] = ta.rsi(df['Close'], length=14)
    
    # 2. EMA (Exponential Moving Average) - Trend direction
    df['EMA_20'] = ta.ema(df['Close'], length=20)
    df['EMA_50'] = ta.ema(df['Close'], length=50)

    # Get the latest values
    latest = df.iloc[-1]
    
    return {
        "symbol": symbol,
        "price": round(latest['Close'], 2),
        "rsi": round(latest['RSI'], 2),
        "trend": "Bullish" if latest['EMA_20'] > latest['EMA_50'] else "Bearish"
    }

if __name__ == "__main__":
    # Test with an Indian Stock
    stock = "RELIANCE.NS"
    print(f"Fetching data for {stock}...")
    data = get_stock_data(stock)
    print(data)