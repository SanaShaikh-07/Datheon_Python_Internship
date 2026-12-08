# Task 2: Stock Portfolio Performance Tracker
# Takes stock details from the user, gets the current price (live if possible),
# calculates profit/loss and saves the summary in a CSV file.

import csv                       # to read and write CSV files
import os                        # to find the folder of this file
from datetime import date        # to write today's date in the CSV

# yfinance gives live stock prices. If it is not installed, we skip it.
try:
    import yfinance as yf
except ImportError:
    yf = None

# ---------- File paths ----------
folder = os.path.dirname(os.path.abspath(__file__))
dataset_file = os.path.join(folder, "constituents.csv")        # input file
output_file = os.path.join(folder, "portfolio_summary.csv")    # output file


# ---------- Function 1: read the dataset ----------
def load_companies():
    companies = {}
    with open(dataset_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)                                 # skip header row
        for row in reader:
            companies[row[0].upper()] = row[1]       # symbol -> company name
    return companies


# ---------- Function 2: ask for a valid positive number ----------
def ask_number(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Number must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


# ---------- Function 3: get the current (live) price ----------
def get_current_price(ticker):
    # Try live price first
    if yf is not None:
        try:
            data = yf.Ticker(ticker).history(period="1d")
            price = float(data["Close"].iloc[-1])
            print(f"Live price of {ticker}: {price:.2f}")
            return price
        except Exception:
            print("Could not fetch live price.")
    # If live price is not available, ask the user
    return ask_number("Enter current price per share: ")


# ---------- Main program ----------
def main():
    companies = load_companies()
    portfolio = {}                                   # stores all stocks

    print("=== Stock Portfolio Tracker ===")
    print("Enter your stocks. Type 'done' when finished.\n")

    # Step 1: take stock details from the user
    while True:
        ticker = input("Ticker symbol (example AAPL): ").strip().upper()

        if ticker == "DONE":
            break
        if ticker not in companies:
            print("Ticker not found in the dataset. Try again.\n")
            continue
        if ticker in portfolio:
            print("This stock is already added.\n")
            continue

        quantity = ask_number("Number of shares: ")
        buy_price = ask_number("Buy price per share: ")
        current_price = get_current_price(ticker)

        portfolio[ticker] = {
            "company": companies[ticker],
            "quantity": quantity,
            "buy_price": buy_price,
            "current_price": current_price,
        }
        print("Added:", companies[ticker], "\n")

    if len(portfolio) == 0:
        print("No stocks entered.")
        return

    # Step 2: calculate for every stock
    total_invested = 0
    total_value = 0
    rows = []

    print("\n" + "-" * 70)
    print(f"{'Ticker':<8}{'Qty':>8}{'Buy':>10}{'Now':>10}{'Invested':>12}{'Value':>12}{'Gain %':>10}")
    print("-" * 70)

    for ticker, stock in portfolio.items():
        qty = stock["quantity"]
        buy = stock["buy_price"]
        now = stock["current_price"]

        invested = qty * buy                         # money paid
        value = qty * now                            # money worth now
        gain = value - invested                      # profit (+) or loss (-)
        percent = gain / invested * 100              # gain/loss in %

        total_invested += invested
        total_value += value

        print(f"{ticker:<8}{qty:>8g}{buy:>10.2f}{now:>10.2f}{invested:>12.2f}{value:>12.2f}{percent:>10.2f}")

        rows.append([date.today(), ticker, stock["company"], qty, buy,
                     round(now, 2), round(invested, 2), round(value, 2),
                     round(gain, 2), round(percent, 2)])

    # Step 3: total of the whole portfolio
    total_gain = total_value - total_invested
    total_percent = total_gain / total_invested * 100

    print("-" * 70)
    print(f"Total Invested : {total_invested:.2f}")
    print(f"Total Value    : {total_value:.2f}")
    if total_gain >= 0:
        print(f"Total Profit   : {total_gain:.2f} ({total_percent:.2f}%)")
    else:
        print(f"Total Loss     : {total_gain:.2f} ({total_percent:.2f}%)")

    # Step 4: save everything in the CSV file
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Ticker", "Company", "Quantity", "Buy Price",
                         "Current Price", "Invested", "Current Value",
                         "Gain/Loss", "Gain/Loss %"])
        writer.writerows(rows)
        writer.writerow([date.today(), "TOTAL", "", "", "", "",
                         round(total_invested, 2), round(total_value, 2),
                         round(total_gain, 2), round(total_percent, 2)])

    print("\nSummary saved in portfolio_summary.csv")


main()