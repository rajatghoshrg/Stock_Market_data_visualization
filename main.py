# 4️. Stock Market Trend Analysis 
 
# Objective: 
# Visualize stock price movement and volatility. 
 
# Include: 
# -	Closing price time series 
# -	Volume plot 
# -	Highest price annotation 
# -	Multi-panel subplot design 

import matplotlib.pyplot as plt
import pandas as pd

data= pd.read_csv('stock_market_dataset.csv')
print(data.head())

data['Date'] = pd.to_datetime(data['Date'])
data = data.sort_values('Date')

# Closing price time series 

plt.subplot(2,1,1)
plt.plot(data['Date'], data['Close'], color='green',linestyle='dashed',linewidth=1)
plt.xlabel('Time')
plt.ylabel('Closing Price')
plt.title('Closing Price Time Series')

# Volume plot

plt.subplot(2,1,2)
plt.bar(data['Date'], data['Volume'], color='blue')
plt.xlabel('Time')
plt.ylabel('Volume')
plt.title('Volume Plot')


# Highest price annotation 

max_price = data['Close'].max()
max_date = data.loc[data['Close'].idxmax(),'Date']
plt.annotate(
    f'Highest: {max_price}',
    xy=(max_date,max_price),
    xytext=(max_date,max_price + 5),
    arrowprops=dict()
)

plt.tight_layout()
plt.show()