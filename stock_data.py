import csv
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class DailyData:
    def __init__(self, date, close, volume):
        self.date = date
        self.close = float(close)
        self.volume = int(volume)


class Stock:
    def __init__(self, symbol):
        self.symbol = symbol
        self.history = []

    def add_daily_data(self, data):
        self.history.append(data) 
        
def retrieve_stock_web(dateStart, dateEnd, stock_list):
    import time

    dateFrom = str(int(time.mktime(time.strptime(dateStart, "%m/%d/%y"))))
    dateTo = str(int(time.mktime(time.strptime(dateEnd, "%m/%d/%y"))))

    recordCount = 0

    for stock in stock_list:
        stockSymbol = stock.symbol

        url = "https://finance.yahoo.com/quote/" + stockSymbol + "/history?period1=" + dateFrom + "&period2=" + dateTo + "&interval=1d&filter=history&frequency=1d"

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)

        driver.get(url)
        time.sleep(5)

        # 👇 THIS IS NEW
        soup = BeautifulSoup(driver.page_source, "html.parser")

        table = soup.find("table")

        if table:
            rows = table.find_all("tr")

            for row in rows:
                cols = row.find_all("td")

                if len(cols) == 7:   # only valid rows
                    date = cols[0].text
                    close = cols[5].text.replace(",", "")
                    volume = cols[6].text.replace(",", "")

                    # skip invalid rows
                    if close == "Dividend" or volume == "-":
                        continue

                    try:
                        data = DailyData(date, close, volume)
                        stock.add_daily_data(data)
                        recordCount += 1
                    except:
                        continue

        driver.quit()

    print("Records retrieved:", recordCount)
    
    
def import_stock_web_csv(stock_list, symbol, filename):

    # Find correct stock
    target_stock = None
    for stock in stock_list:
        if stock.symbol == symbol:
            target_stock = stock
            break

    if target_stock is None:
        print("Stock not found")
        return

    # Read CSV file
    with open(filename, newline='') as csvfile:
        datareader = csv.reader(csvfile, delimiter=',')

        next(datareader)  # skip header

        count = 0

        for row in datareader:
            
            if len(row) == 1:
                row = row[0].split(",")
            try:
                date = row[0]
                close = row[4]
                volume = row[6]

                data = DailyData(date, close, volume)
                target_stock.add_daily_data(data)
                count += 1
            except:
                continue

    print("CSV records imported:", count)    