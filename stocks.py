# ================================
# STOCK MARKET ANALYSIS PROJECT
# ================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf

stock = yf.download("AAPL", start="2022-01-01", end="2024-01-01")

# -------- CHECK DATA --------
print("First 5 rows:\n", stock.head())
print("\nDataset Info:\n")
print(stock.info())

# -------- GRAPH 1: CLOSING PRICE --------
plt.figure(figsize=(10,5))
plt.plot(stock['Close'])
plt.title("Closing Price of Apple Stock")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid()
plt.savefig("graph1_closing_price.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

# -------- MOVING AVERAGES --------
stock['MA50'] = stock['Close'].rolling(window=50).mean()
stock['MA100'] = stock['Close'].rolling(window=100).mean()

# # -------- GRAPH 2: MOVING AVERAGES --------
plt.figure(figsize=(10,5))
plt.plot(stock['Close'], label='Close Price')
plt.plot(stock['MA50'], label='50 Day MA')
plt.plot(stock['MA100'], label='100 Day MA')
plt.legend()
plt.title("Moving Averages Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid()
plt.savefig("graph2_moving_avg.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

# # -------- DAILY RETURNS --------
stock['Returns'] = stock['Close'].pct_change()

# -------- GRAPH 3: RETURNS HISTOGRAM --------
plt.figure(figsize=(8,5))
plt.hist(stock['Returns'].dropna(), bins=50)
plt.title("Daily Returns Distribution")
plt.xlabel("Returns")
plt.ylabel("Frequency")
plt.grid()
plt.savefig("graph3_returns.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

# -------- VOLATILITY --------
volatility = stock['Returns'].std()
print("\nVolatility of stock:", volatility)

# -------- CORRELATION --------
correlation = stock[['Close','MA50','MA100']].corr()
print("\nCorrelation Matrix:\n", correlation)

# -------- GRAPH 4: HEATMAP --------
plt.figure(figsize=(6,5))
plt.imshow(correlation)
plt.colorbar()
plt.xticks(range(len(correlation.columns)), correlation.columns)
plt.yticks(range(len(correlation.columns)), correlation.columns)
plt.title("Correlation Heatmap")

plt.savefig("graph4_heatmap.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

print("\n✅ All graphs saved successfully!")
