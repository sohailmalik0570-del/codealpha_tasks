import csv

STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 410.0,
    "AMZN": 175.0,
}


def run_portfolio_tracker():
  portfolio = []
  total_value = 0.0

  print("=== Stock Portfolio Tracker ===")
  print("Available stocks and prices (USD):")
  for symbol, price in STOCK_PRICES.items():
    print(f"  {symbol}: ${price:.2f}")
  print("Type 'done' when finished adding stocks.\n")

  while True:
    symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()
    if symbol == "DONE":
      break

    if symbol not in STOCK_PRICES:
      print("Stock not found in price list. Please choose an available stock.\n")
      continue

    try:
      quantity = float(input(f"Enter quantity for {symbol}: ").strip())
      if quantity <= 0:
        print("Quantity must be greater than 0.\n")
        continue
    except ValueError:
      print("Please enter a valid number for quantity.\n")
      continue

    price = STOCK_PRICES[symbol]
    value = price * quantity
    total_value += value
    portfolio.append({
        "symbol": symbol,
        "quantity": quantity,
        "price": price,
        "value": value,
    })
    print(f"Added {quantity} x {symbol} = ${value:.2f}\n")

  if not portfolio:
    print("No stocks were added to your portfolio.")
    return

  print("\n--- Portfolio Summary ---")
  for item in portfolio:
    print(
        f"{item['symbol']}: {item['quantity']} shares @ ${item['price']:.2f}"
        f" = ${item['value']:.2f}"
    )
  print(f"Total Investment Value: ${total_value:.2f}")

  save_choice = (
      input("\nSave summary to a file? (txt / csv / no): ").strip().lower()
  )
  if save_choice == "txt":
    with open("portfolio_summary.txt", "w", encoding="utf-8") as file:
      file.write("Stock Portfolio Summary\n")
      file.write("-----------------------\n")
      for item in portfolio:
        file.write(
            f"{item['symbol']}: {item['quantity']} shares @ ${item['price']:.2f}"
            f" = ${item['value']:.2f}\n"
        )
      file.write(f"\nTotal Investment Value: ${total_value:.2f}\n")
    print("Saved to portfolio_summary.txt")
  elif save_choice == "csv":
    with open(
        "portfolio_summary.csv", "w", newline="", encoding="utf-8"
    ) as file:
      writer = csv.DictWriter(
          file, fieldnames=["symbol", "quantity", "price", "value"]
      )
      writer.writeheader()
      writer.writerows(portfolio)
    print("Saved to portfolio_summary.csv")


if __name__ == "__main__":
  run_portfolio_tracker()
