stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}
total = 0
print("📈 Stock Portfolio Tracker")
n = int(input("Enter number of stocks: "))
for i in range(n):
    stock = input("Enter stock name (AAPL/TSLA/GOOG/MSFT): ").upper()
    qty = int(input("Enter quantity: "))
    if stock in stocks:
        amount = stocks[stock] * qty
        total += amount
        print("Stock Price =", stocks[stock])
        print("Total Value =", amount)
    else:
        print("❌ Invalid Stock Name")
print("\n💰 Total Investment =", total)
