# Stock Data Analyzer

## Overview

The Stock Data Analyzer is a Python-based application developed to retrieve, process, and analyze stock market data. The system supports multiple data sources, including web scraping from Yahoo Finance and importing data from CSV files. It provides both a console-based interface and a graphical user interface (GUI) for user interaction.

The application is designed using object-oriented programming principles and allows users to manage stock symbols, store historical data, generate reports, and visualize stock trends.

---

## Project Structure

```bash
Stock-Data-Analyser/
│
├── stock_data.py
├── stock_console.py
├── stock_gui.py
├── test.py
├── test_driver.py
├── MSFT.csv
└── README.md
```

### File Descriptions

* **stock_data.py**
  Contains the core logic of the application, including the implementation of the `Stock` and `DailyData` classes. It also includes functions for retrieving stock data from the web and importing data from CSV files.

* **stock_console.py**
  Implements a menu-driven console interface that allows users to manage stocks, add daily data, generate reports, visualize charts, and handle data input.

* **stock_gui.py**
  Provides a graphical user interface using Tkinter. It enables users to retrieve stock data from the web and import CSV data through interactive buttons.

* **test.py**
  Used for testing individual functionalities such as data retrieval and CSV import.

* **test_driver.py**
  Serves as a driver script to test and validate multiple components of the system.

* **MSFT.csv**
  A sample CSV file containing historical stock data used for testing the CSV import functionality.

---

## Features

* Retrieval of stock data from Yahoo Finance using Selenium
* Import of stock data from CSV files
* Management of stock symbols and historical data
* Generation of structured stock reports
* Visualization of stock trends using charts (Matplotlib)
* Console-based interactive menu system
* Graphical user interface using Tkinter

---

## Technologies Used

* Python
* Selenium (Web Scraping)
* Tkinter (Graphical User Interface)
* Matplotlib (Data Visualization)
* CSV Module (File Handling)

---

## Installation and Setup

1. Install Python (version 3.10 or higher recommended).

2. Install required dependencies:

```bash
pip install selenium matplotlib
```

3. Download and install the appropriate version of ChromeDriver compatible with your installed Google Chrome browser. Ensure that ChromeDriver is added to the system PATH or placed in the project directory.

---

## Running the Application

### Console Application

```bash
python stock_console.py
```

This launches the menu-driven console interface where users can perform all available operations.

---

### GUI Application

```bash
python stock_gui.py
```

This launches the graphical interface for retrieving web data and importing CSV data.

---

## CSV File Format

The CSV file used for importing stock data should follow the structure below:

```text
Date,Open,High,Low,Close,Adj Close,Volume
2025-01-30,420,425,418,422,422,25000000
```

---

## System Functionality

The system operates in the following stages:

1. User interaction through console or GUI.
2. Data acquisition from:

   * Yahoo Finance (via Selenium)
   * CSV files (local storage)
3. Data processing using object-oriented structures:

   * `Stock` class stores stock symbols and history.
   * `DailyData` class stores individual records.
4. Data storage in memory using lists.
5. Output generation in the form of reports and graphical charts.

---

## Testing

The project includes testing scripts to validate functionality:

```bash
python test.py
python test_driver.py
```

---

## Conclusion

The Stock Data Analyzer demonstrates the integration of web scraping, file handling, data processing, and visualization techniques within a single application. The modular design and separation of concerns make the system maintainable and extensible for future enhancements.

---

## Author

Your Name

---

## Note

This project is developed for academic purposes.
