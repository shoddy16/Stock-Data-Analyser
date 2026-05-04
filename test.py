from stock_data import Stock, import_stock_web_csv

stock_list = [Stock("MSFT")]
import_stock_web_csv(stock_list, "MSFT", "c:/Users/Bhushan Waingankar/Desktop/sjsu assignments/spring 2026/python data 200/Stockfolder/MSFT.csv")

for stock in stock_list:
    print("\nStock:", stock.symbol)
    for data in stock.history:
        print(data.date, data.close, data.volume)