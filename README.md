**Bitcoin Market Sentiment vs Trader Performance Analysis**
**Project Overview**
This project analyzes the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader performance using historical trading data from Hyperliquid.
The goal is to uncover hidden trading patterns, understand trader behavior during different market conditions, and generate insights that can help build smarter trading strategies.

**Objectives**

Analyze trader profitability during Fear and Greed markets
Understand Buy/Sell behavior under different sentiments
Study trade size and risk-taking patterns
Discover correlations between trading metrics
Generate actionable business insights

**Datasets Used**
**1. Bitcoin Fear & Greed Index Dataset**
Contains:Date,Fear/Greed classification,Sentiment value

**2. Historical Trader Dataset**
Contains:Account,Coin,Execution Price,Size USD,Side,Closed PnL,Fee,Timestamp,Direction,Transaction details

**Technologies Used**
Python
Pandas
NumPy
Matplotlib
Seaborn

**Project Workflow**
Data Loading
Data Cleaning
Timestamp Conversion
Dataset Merging
Exploratory Data Analysis (EDA)
Data Visualization
Correlation Analysis
Insight Generation
Trading Recommendations

**Key Analysis Performed**
Profitability Analysis
Average profit during Fear vs Greed
Total profit comparison
Trader Behavior Analysis
Buy vs Sell activity
Trading frequency
Risk Analysis
Trade size distribution
Fee analysis
Coin Performance
Top profitable coins
Correlation Analysis
Relationships between trading variables

**Visualizations Included**

Average Profit by Market Sentiment
Buy vs Sell Trades by Sentiment
Profit Distribution
Trade Size Distribution
Trading Fee Analysis
Correlation Heatmap
Daily Trading Activity
Top Coins by Profit
Top Traders by Profit

**Key Insights**
Traders are more active during Greed markets
Trade sizes increase during Greed periods, indicating higher risk appetite
Fear markets show more cautious trading behavior
A small percentage of traders generate most profits
Market sentiment strongly influences trading direction
Business Recommendations
Use sentiment indicators as additional trading signals
Reduce aggressive position sizing during extreme Greed periods
Implement stricter risk management during volatile markets
Monitor trader activity trends to identify market momentum

**Installation**
Install required libraries:
pip install pandas numpy matplotlib seaborn

Conclusion
This project demonstrates how Bitcoin market sentiment impacts trader behavior, profitability, and trading activity. The analysis highlights the importance of sentiment-aware trading strategies and risk management in crypto markets.
