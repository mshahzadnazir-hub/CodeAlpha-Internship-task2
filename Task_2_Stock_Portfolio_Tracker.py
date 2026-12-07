"""CodeAlpha Python Internship: Task 2, Stock Portfolio Tracker.
"""

import csv


# Predefined sample prices supplied for this beginner project (USD per share).
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def format_money(amount):
    return f"${amount:,.2f}"


def display_available_stocks():
    print("\nAVAILABLE STOCKS")
    print("-" * 35)
    print(f"{'Symbol':<12}{'Price per share':>20}")
    print("-" * 35)

    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<12}{format_money(price):>20}")

    print("-" * 35)
    print("These are predefined sample prices, not live market prices.")


def get_stock_symbol():
    while True:
        symbol = input("Enter a stock symbol (or type 'done' to finish): ").strip().upper()

        if symbol == "DONE":
            return None

        if not symbol:
            print("Please enter a stock symbol, or type 'done' to finish.")
        elif symbol not in STOCK_PRICES:
            print("That stock is not in the available list. Please try again.")
        else:
            return symbol


def get_positive_quantity(symbol):
    while True:
        quantity_text = input(f"Enter the number of {symbol} shares: ").strip()

        if not quantity_text:
            print("Quantity cannot be empty. Please enter a positive whole number.")
        elif not quantity_text.isdigit():
            print("Invalid quantity. Enter a whole number, such as 5.")
        elif int(quantity_text) <= 0:
            print("Quantity must be greater than zero.")
        else:
            return int(quantity_text)


def collect_portfolio():
    portfolio = {}

    print("\nAdd stocks to your portfolio. Type 'done' when you finish.")

    while True:
        symbol = get_stock_symbol()

        if symbol is None:
            break

        quantity = get_positive_quantity(symbol)
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity

        print(f"Added {quantity} share(s) of {symbol}.")
        print(f"Total {symbol} shares in your portfolio: {portfolio[symbol]}\n")

    return portfolio


def calculate_portfolio(portfolio):
    holdings = []
    total_value = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        holding_value = price * quantity
        holdings.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": holding_value,
        })
        total_value += holding_value

    return holdings, total_value


def display_portfolio(holdings, total_value):
    print("\n" + "=" * 66)
    print("                         PORTFOLIO SUMMARY")
    print("=" * 66)

    if not holdings:
        print("Your portfolio is empty. No stocks were added.")
        print("=" * 66)
        return

    print(f"{'STOCK':<12}{'QUANTITY':>12}{'PRICE / SHARE':>20}{'TOTAL VALUE':>20}")
    print("-" * 66)

    for holding in holdings:
        print(
            f"{holding['symbol']:<12}"
            f"{holding['quantity']:>12,}"
            f"{format_money(holding['price']):>20}"
            f"{format_money(holding['value']):>20}"
        )

    print("-" * 66)
    print(f"{'TOTAL PORTFOLIO VALUE':<44}{format_money(total_value):>22}")
    print("=" * 66)
    print("Note: Values use the predefined sample prices in this program.")


def save_as_text(holdings, total_value, filename="portfolio_report.txt"):
    with open(filename, "w", encoding="utf-8") as report:
        report.write("STOCK PORTFOLIO REPORT\n")
        report.write("=" * 50 + "\n")
        report.write("Prices are predefined sample prices, not live market data.\n\n")
        report.write(f"{'STOCK':<12}{'QUANTITY':>10}{'PRICE':>14}{'VALUE':>14}\n")
        report.write("-" * 50 + "\n")

        for holding in holdings:
            report.write(
                f"{holding['symbol']:<12}"
                f"{holding['quantity']:>10}"
                f"{format_money(holding['price']):>14}"
                f"{format_money(holding['value']):>14}\n"
            )

        report.write("-" * 50 + "\n")
        report.write(f"TOTAL PORTFOLIO VALUE: {format_money(total_value)}\n")


def save_as_csv(holdings, total_value, filename="portfolio_report.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as report:
        writer = csv.writer(report)
        writer.writerow(["Stock Symbol", "Quantity", "Price per Share (USD)", "Total Value (USD)"])

        for holding in holdings:
            writer.writerow([
                holding["symbol"],
                holding["quantity"],
                holding["price"],
                holding["value"],
            ])

        writer.writerow([])
        writer.writerow(["", "", "Portfolio Total (USD)", total_value])


def ask_save_format():
    while True:
        choice = input("Save report? Enter txt, csv, both, or no: ").strip().lower()

        if choice in {"txt", "csv", "both", "no"}:
            return choice

        print("Please choose txt, csv, both, or no.")


def main():
    print("=" * 46)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 46)
    print("Calculate the value of your selected stock holdings.")

    display_available_stocks()
    portfolio = collect_portfolio()

    if not portfolio:
        print("\nNo portfolio was created because no stocks were entered.")
        print("Thank you for using the Stock Portfolio Tracker.")
        return

    holdings, total_value = calculate_portfolio(portfolio)
    display_portfolio(holdings, total_value)

    save_choice = ask_save_format()

    try:
        if save_choice in {"txt", "both"}:
            save_as_text(holdings, total_value)
            print("Text report saved as portfolio_report.txt")

        if save_choice in {"csv", "both"}:
            save_as_csv(holdings, total_value)
            print("CSV report saved as portfolio_report.csv")

        if save_choice == "no":
            print("No report was saved.")

    except OSError as error:
        print(f"The report could not be saved: {error}")

    print("\nThank you for using the Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
