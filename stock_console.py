
from stock_data import Stock, DailyData, retrieve_stock_web, import_stock_web_csv
import matplotlib.pyplot as plt


stock_list = []



def find_stock(symbol):
    for s in stock_list:
        if s.symbol == symbol:
            return s
    return None



def manage_stocks():
    while True:
        print("\nManage Stocks ---")
        print("1 - Add Stock")
        print("2 - Delete Stock")
        print("3 - List Stocks")
        print("0 - Back")

        choice = input("Enter option: ")

        if choice == "1":
            symbol = input("Enter symbol: ").upper()
            stock_list.append(Stock(symbol))
            print("Stock added.")

        elif choice == "2":
            symbol = input("Enter symbol to delete: ").upper()
            stock = find_stock(symbol)
            if stock:
                stock_list.remove(stock)
                print("Stock removed.")
            else:
                print("Stock not found.")

        elif choice == "3":
            print("\nStocks:")
            for s in stock_list:
                print(s.symbol)

        elif choice == "0":
            break

        else:
            print("Invalid option")



def add_daily_data():
    symbol = input("Enter symbol: ").upper()
    stock = find_stock(symbol)

    if not stock:
        print("Stock not found.")
        return

    date = input("Enter date (YYYY-MM-DD): ")
    close = input("Enter closing price: ")
    volume = input("Enter volume: ")

    try:
        data = DailyData(date, close, volume)
        stock.add_daily_data(data)
        print("Daily data added.")
    except:
        print("Invalid data entered.")



def show_report():
    print("\n--- Stock Report ---")

    for stock in stock_list:
        print(f"\nReport for: {stock.symbol}")
        print("Date\t\tClose\tVolume")

        if len(stock.history) == 0:
            print("*** No daily history ***")
        else:
            for d in stock.history:
                print(f"{d.date}\t{d.close}\t{d.volume}")

    print("\n--- Report Complete ---\n")



def show_chart():
    if not stock_list:
        print("No stocks available.")
        return

    symbol = input("Enter symbol for chart: ").upper()
    stock = find_stock(symbol)

    if not stock:
        print("Stock not found.")
        return

    if not stock.history:
        print("No data available.")
        return

    dates = [d.date for d in stock.history]
    closes = [d.close for d in stock.history]

    plt.figure()
    plt.plot(dates, closes)
    plt.title(f"{symbol} Closing Prices")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def manage_data():
    while True:
        print("\nManage Data ---")
        print("1 - Retrieve Data from Web")
        print("2 - Import CSV File")
        print("0 - Back")

        choice = input("Enter option: ")

        if choice == "1":
            if not stock_list:
                print("Add stock first.")
                continue

            dateFrom = input("Enter start date (MM/DD/YY): ")
            dateTo = input("Enter end date (MM/DD/YY): ")

            try:
                retrieve_stock_web(dateFrom, dateTo, stock_list)
                print("Web data retrieved.")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "2":
            if not stock_list:
                print("Add stock first.")
                continue

            symbol = input("Enter symbol: ").upper()
            filename = input("Enter CSV path: ")

            try:
                import_stock_web_csv(stock_list, symbol, filename)
                print("CSV imported.")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "0":
            break

        else:
            print("Invalid option")



def main():
    while True:
        print("\nStock Analyzer ---")
        print("1 - Manage Stocks")
        print("2 - Add Daily Data")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data")
        print("0 - Exit")

        choice = input("Enter option: ").strip()

        if choice == "1":
            manage_stocks()

        elif choice == "2":
            add_daily_data()

        elif choice == "3":
            show_report()

        elif choice == "4":
            show_chart()

        elif choice == "5":
            manage_data()

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid option")



if __name__ == "__main__":
    main()

