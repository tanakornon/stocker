import yfinance as yf
import pandas_ta as ta
import numpy as np

symbols = [
    # "ABVE",
    # "OKLO",
    # "ONDS",
    "RANI"
]


for symbol in symbols:
    print(f"Fetching data for {symbol}...")
    df = yf.download(symbol, period="3mo", interval="1d", auto_adjust=True)

    df['Swing_High'] = (df['High'] > df['High'].shift(1)) & (df['High'] > df['High'].shift(-1))
    df['Swing_Low'] = (df['Low'] < df['Low'].shift(1)) & (df['Low'] < df['Low'].shift(-1))

    last_close =  df['Close'].iloc[-1]
    support_levels = df.loc[df['Swing_Low'], 'Low'].tail(5).values.ravel().tolist()
    resistance_levels = df.loc[df['Swing_High'], 'High'].tail(5).values.ravel().tolist()


    support_levels.sort(reverse=True)
    resistance_levels.sort()

    print(f"\n=== {symbol} ===")
    print(f"Last Close: {last_close}")
    print(f"Support Levels: {support_levels}")
    print(f"Resistance Levels: {resistance_levels}")

# import matplotlib.pyplot as plt

# symbol = "BYND"
# df = yf.download(symbol, period="3mo", interval="1d", auto_adjust=True)

# plt.figure(figsize=(10,5))
# plt.plot(df['Close'], label='Close Price', color='blue')

# # วาดเส้นแนวรับ-แนวต้าน
# for s in results[symbol]['support_levels']:
#     plt.axhline(s, color='green', linestyle='--', alpha=0.5)
# for r in results[symbol]['resistance_levels']:
#     plt.axhline(r, color='red', linestyle='--', alpha=0.5)

# plt.title(f"{symbol} Support / Resistance Levels")
# plt.legend()
# plt.show()