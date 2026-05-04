
import tkinter as tk
from tkinter import simpledialog, messagebox, filedialog

# import your backend functions
from stock_data import Stock, retrieve_stock_web, import_stock_web_csv

# -------------------------
# GLOBAL STOCK LIST
# -------------------------
stock_list = [Stock("MSFT")]


# -------------------------
# DISPLAY FUNCTION (IMPORTANT)
# -------------------------
def display_stock_data():
    output_text.delete(1.0, tk.END)

    for stock in stock_list:
        output_text.insert(tk.END, f"\nStock: {stock.symbol}\n")
        output_text.insert(tk.END, "Date\t\tClose\tVolume\n")
        output_text.insert(tk.END, "-" * 40 + "\n")

        for data in stock.history:
            output_text.insert(
                tk.END,
                f"{data.date}\t{data.close}\t{data.volume}\n"
            )


# -------------------------
# WEB SCRAPING FUNCTION
# -------------------------
def scrape_web():
    dateFrom = simpledialog.askstring(
        "Start Date", "Enter Start Date (MM/DD/YY)"
    )
    dateTo = simpledialog.askstring(
        "End Date", "Enter End Date (MM/DD/YY)"
    )

    if not dateFrom or not dateTo:
        messagebox.showerror("Error", "Dates cannot be empty")
        return

    try:
        retrieve_stock_web(dateFrom, dateTo, stock_list)
        display_stock_data()
        messagebox.showinfo("Success", "Web data retrieved successfully")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to retrieve data:\n{e}")


# -------------------------
# CSV IMPORT FUNCTION
# -------------------------
def import_csv():
    filename = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV Files", "*.csv")]
    )

    if filename == "":
        return

    try:
        # using MSFT since that's your stock
        import_stock_web_csv(stock_list, "MSFT", filename)
        display_stock_data()
        messagebox.showinfo("Success", "CSV data imported successfully")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to import CSV:\n{e}")


# -------------------------
# GUI SETUP
# -------------------------
root = tk.Tk()
root.title("Stock Analyzer")
root.geometry("600x400")

# Buttons
btn_scrape = tk.Button(root, text="Scrape Web Data", command=scrape_web)
btn_scrape.pack(pady=10)

btn_csv = tk.Button(root, text="Import CSV Data", command=import_csv)
btn_csv.pack(pady=10)

# Output display
output_text = tk.Text(root, height=15, width=70)
output_text.pack(pady=10)

# Run app
root.mainloop()
