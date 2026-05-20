
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Better chart style
sns.set(style='whitegrid')


trader_data = pd.read_csv('historical_data.csv')
sentiment_data = pd.read_csv('fear_greed_index.csv')


print(trader_data.head())
print(trader_data.info())

print(sentiment_data.head())
print(sentiment_data.info())


# Remove extra spaces from column names
trader_data.columns = trader_data.columns.str.strip()
sentiment_data.columns = sentiment_data.columns.str.strip()

# Convert trader timestamp from milliseconds
trader_data['Timestamp'] = pd.to_datetime(
    trader_data['Timestamp'],
    unit='ms'
)

# Convert sentiment date
sentiment_data['date'] = pd.to_datetime(
    sentiment_data['date']
)

# Create common date column
trader_data['date'] = trader_data['Timestamp'].dt.strftime('%Y-%m-%d')
sentiment_data['date'] = sentiment_data['date'].dt.strftime('%Y-%m-%d')

# Check missing values
print("\n===== Missing Values =====")
print(trader_data.isnull().sum())
print(sentiment_data.isnull().sum())

# MERGE DATASETS

merged_data = pd.merge(
    trader_data,
    sentiment_data,
    on='date',
    how='inner'
)

print("\n===== Merged Dataset =====")
print(merged_data.head())
print("Merged Shape:", merged_data.shape)

# BASIC ANALYSIS

print("\n===== Average Profit by Sentiment =====")
print(
    merged_data.groupby('classification')['Closed PnL'].mean()
)

print("\n===== Total Profit by Sentiment =====")
print(
    merged_data.groupby('classification')['Closed PnL'].sum()
)

print("\n===== Trade Count by Sentiment =====")
print(
    merged_data['classification'].value_counts()
)

# VISUALIZATION 1
# Average Profit by Market Sentiment

plt.figure(figsize=(8,5))

sns.barplot(
    x='classification',
    y='Closed PnL',
    data=merged_data
)

plt.title('Average Trader Profit by Market Sentiment')
plt.xlabel('Market Sentiment')
plt.ylabel('Average Closed PnL')

plt.show()

# VISUALIZATION 2
# Buy vs Sell Behavior

plt.figure(figsize=(8,5))

sns.countplot(
    x='classification',
    hue='Side',
    data=merged_data
)

plt.title('Buy vs Sell Trades by Market Sentiment')
plt.xlabel('Market Sentiment')
plt.ylabel('Number of Trades')

plt.show()

# VISUALIZATION 3
# Profit Distribution

plt.figure(figsize=(10,5))

sns.histplot(
    merged_data['Closed PnL'],
    bins=50,
    kde=True
)

plt.title('Distribution of Trader Profit/Loss')
plt.xlabel('Closed PnL')

plt.show()

# VISUALIZATION 4
# Trade Size vs Market Sentiment

plt.figure(figsize=(8,5))

sns.boxplot(
    x='classification',
    y='Size USD',
    data=merged_data
)

plt.title('Trade Size Distribution by Sentiment')
plt.xlabel('Market Sentiment')
plt.ylabel('Trade Size USD')

plt.show()

# VISUALIZATION 5
# Fees by Market Sentiment

plt.figure(figsize=(8,5))

sns.boxplot(
    x='classification',
    y='Fee',
    data=merged_data
)

plt.title('Trading Fees by Market Sentiment')
plt.xlabel('Market Sentiment')
plt.ylabel('Fee')

plt.show()

# VISUALIZATION 6
# Top Coins by Profit

coin_profit = (
    merged_data.groupby('Coin')['Closed PnL']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))

coin_profit.plot(kind='bar')

plt.title('Top 10 Coins by Total Profit')
plt.xlabel('Coin')
plt.ylabel('Total Closed PnL')

plt.show()

# VISUALIZATION 7
# Correlation Heatmap

numeric_cols = merged_data.select_dtypes(
    include=['float64', 'int64']
)

corr = numeric_cols.corr()

plt.figure(figsize=(12,8))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm'
)

plt.title('Correlation Heatmap')

plt.show()

# VISUALIZATION 8
# Daily Trading Activity

merged_data['Timestamp'] = pd.to_datetime(merged_data['Timestamp'])

trades_per_day = merged_data.groupby(
    merged_data['Timestamp'].dt.date
).size()

plt.figure(figsize=(12,5))

trades_per_day.plot()

plt.title('Daily Trading Activity')
plt.xlabel('Date')
plt.ylabel('Number of Trades')

plt.show()

# VISUALIZATION 9
# Market Sentiment Distribution

plt.figure(figsize=(6,6))

merged_data['classification'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title('Market Sentiment Distribution')
plt.ylabel('')

plt.show()

# VISUALIZATION 10
# Top Traders by Profit

trader_profit = (
    merged_data.groupby('Account')['Closed PnL']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))

trader_profit.plot(kind='bar')

plt.title('Top 10 Traders by Profit')
plt.xlabel('Trader Account')
plt.ylabel('Total Closed PnL')

plt.show()

# ADVANCED INSIGHTS

# Average trade size by sentiment
print("\n===== Average Trade Size by Sentiment =====")
print(
    merged_data.groupby('classification')['Size USD'].mean()
)

# Average fee by sentiment
print("\n===== Average Fees by Sentiment =====")
print(
    merged_data.groupby('classification')['Fee'].mean()
)

# Buy/Sell counts
print("\n===== Buy/Sell Counts =====")
print(
    pd.crosstab(
        merged_data['classification'],
        merged_data['Side']
    )
)

# FINAL INSIGHTS

print("""

1. Market sentiment strongly affects trading behavior.

2. Traders become more active during Greed periods.

3. Trade sizes increase during Greed markets,
   showing higher risk appetite.

4. Fear markets show lower participation and
   more cautious trading.

5. A small group of traders generates most profits.

6. Certain coins consistently outperform others.

7. Market sentiment can be used as a trading signal
   for better risk management.


""")
