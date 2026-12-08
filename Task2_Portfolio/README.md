# Stock Portfolio Performance Tracker

A console-based Python program that tracks an investment portfolio and saves a summary to a CSV file.

## Features
- Validates ticker symbols against the S&P 500 dataset (constituents.csv)
- Takes quantity and buy price for each stock
- Fetches the live price using yfinance if it is installed (optional)
- If live price is not available, asks the user to enter the current price
- Calculates invested amount, current value and gain/loss (% too) per stock
- Shows total portfolio profit or loss
- Saves the summary in portfolio_summary.csv using the csv module

## Files
- portfolio.py : main program
- constituents.csv : S&P 500 ticker dataset
- portfolio_summary.csv : generated output

## How to Run
1. Install Python 3
2. (Optional) Install live prices: pip install yfinance
3. Run: python portfolio.py
4. Enter ticker, shares and buy price. Type done to finish.

## Sample Output
AAPL: 10 shares, buy 150, now 180, gain 20.00%
MSFT: 5 shares, buy 300, now 280, gain -6.67%
Total Invested: 3000.00 | Total Value: 3200.00 | Total Profit: 200.00 (6.67%)

## Author
Sana Shaikh, BCA Student