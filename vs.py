# =========================================================
# ADVANCED STOCK PORTFOLIO TRACKER
# =========================================================
# Features:
# ✔ GUI using Tkinter
# ✔ Dark/Light Theme
# ✔ Portfolio Dashboard
# ✔ Search Feature
# ✔ Profit/Loss Analysis
# ✔ Percentage Growth
# ✔ Pie Chart
# ✔ Bar Chart
# ✔ Profit/Loss Graph
# ✔ CSV Report Saving
# ✔ Live Clock
# ✔ Scrollable Table
# ✔ Error Handling
# =========================================================

import tkinter as tk
from tkinter import ttk, messagebox
import csv
from datetime import datetime

# =========================================================
# STOCK DATABASE
# =========================================================

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 170,
    "MSFT": 320,
    "META": 300,
    "NFLX": 450,
    "NVDA": 500,
    "AMD": 160,
    "INTC": 120,
    "BABA": 90,
    "UBER": 75,
    "ORCL": 130,
    "IBM": 190,
    "SONY": 110
}

# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()
root.title("Advanced Stock Portfolio Tracker")
root.geometry("1250x750")

# =========================================================
# THEMES
# =========================================================

dark_theme = {
    "bg": "#1e1e2f",
    "fg": "white",
    "button": "#007bff"
}

light_theme = {
    "bg": "#f5f5f5",
    "fg": "black",
    "button": "#0052cc"
}

current_theme = dark_theme

root.configure(bg=current_theme["bg"])

# =========================================================
# VARIABLES
# =========================================================

portfolio = []
total_investment = 0

# =========================================================
# FUNCTIONS
# =========================================================

def apply_theme(theme):

    root.configure(bg=theme["bg"])

    heading.config(bg=theme["bg"], fg="cyan")
    clock_label.config(bg=theme["bg"], fg=theme["fg"])
    dashboard_frame.config(bg=theme["bg"])
    total_label.config(bg=theme["bg"], fg="lightgreen")
    available_label.config(bg=theme["bg"], fg="orange")
    footer.config(bg=theme["bg"], fg="gray")

def toggle_theme():

    global current_theme

    if current_theme == dark_theme:
        current_theme = light_theme
    else:
        current_theme = dark_theme

    apply_theme(current_theme)

# =========================================================
# CLOCK
# =========================================================

def update_clock():

    current_time = datetime.now().strftime("%d-%m-%Y  %H:%M:%S")

    clock_label.config(text=current_time)

    root.after(1000, update_clock)

# =========================================================
# ADD STOCK
# =========================================================

def add_stock():

    global total_investment

    stock = stock_entry.get().upper()

    if stock not in stock_prices:
        messagebox.showerror("Error", "Stock not found!")
        return

    try:
        quantity = int(quantity_entry.get())
        buy_price = float(buy_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid values!")
        return

    current_price = stock_prices[stock]

    investment = quantity * buy_price

    profit_loss = (current_price - buy_price) * quantity

    growth = ((current_price - buy_price) / buy_price) * 100

    portfolio.append([
        stock,
        quantity,
        buy_price,
        current_price,
        profit_loss,
        growth
    ])

    tree.insert(
        "",
        tk.END,
        values=(
            stock,
            quantity,
            buy_price,
            current_price,
            round(profit_loss, 2),
            round(growth, 2)
        )
    )

    total_investment += investment

    total_label.config(
        text=f"Total Investment: ${round(total_investment,2)}"
    )

    stock_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    buy_entry.delete(0, tk.END)

# =========================================================
# SEARCH STOCK
# =========================================================

def search_stock():

    search = search_entry.get().upper()

    found = False

    for item in tree.get_children():

        values = tree.item(item)["values"]

        if values[0] == search:

            tree.selection_set(item)
            tree.focus(item)

            found = True

            break

    if not found:
        messagebox.showinfo("Search", "Stock not found in portfolio!")

# =========================================================
# SAVE CSV
# =========================================================

def save_report():

    with open("advanced_portfolio_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Stock",
            "Quantity",
            "Buy Price",
            "Current Price",
            "Profit/Loss",
            "Growth %"
        ])

        for item in portfolio:
            writer.writerow(item)

    messagebox.showinfo("Saved", "CSV Report Saved!")

# =========================================================
# PIE CHART
# =========================================================

def show_pie_chart():

    stocks = []
    investments = []

    for item in portfolio:

        stocks.append(item[0])

        investments.append(item[1] * item[2])

    if len(stocks) == 0:
        messagebox.showerror("Error", "No data available!")
        return

    plt.figure(figsize=(7,7))

    plt.pie(investments, labels=stocks, autopct="%1.1f%%")

    plt.title("Portfolio Distribution")

    plt.show()

# =========================================================
# BAR CHART
# =========================================================

def show_bar_chart():

    stocks = []
    investments = []

    for item in portfolio:

        stocks.append(item[0])

        investments.append(item[1] * item[2])

    if len(stocks) == 0:
        messagebox.showerror("Error", "No data available!")
        return

    plt.figure(figsize=(8,5))

    plt.bar(stocks, investments)

    plt.xlabel("Stocks")

    plt.ylabel("Investment")

    plt.title("Investment Comparison")

    plt.show()

# =========================================================
# PROFIT LOSS GRAPH
# =========================================================

def show_profit_graph():

    stocks = []
    profits = []

    for item in portfolio:

        stocks.append(item[0])

        profits.append(item[4])

    if len(stocks) == 0:
        messagebox.showerror("Error", "No data available!")
        return

    plt.figure(figsize=(8,5))

    plt.plot(stocks, profits, marker="o")

    plt.xlabel("Stocks")

    plt.ylabel("Profit / Loss")

    plt.title("Profit & Loss Analysis")

    plt.grid(True)

    plt.show()

# =========================================================
# CLEAR DATA
# =========================================================

def clear_data():

    global total_investment

    for item in tree.get_children():
        tree.delete(item)

    portfolio.clear()

    total_investment = 0

    total_label.config(text="Total Investment: $0")

# =========================================================
# HEADING
# =========================================================

heading = tk.Label(
    root,
    text="ADVANCED STOCK PORTFOLIO TRACKER",
    font=("Arial", 24, "bold"),
    bg=current_theme["bg"],
    fg="cyan"
)

heading.pack(pady=10)

# =========================================================
# CLOCK LABEL
# =========================================================

clock_label = tk.Label(
    root,
    font=("Arial", 12),
    bg=current_theme["bg"],
    fg="white"
)

clock_label.pack()

update_clock()

# =========================================================
# DASHBOARD
# =========================================================

dashboard_frame = tk.Frame(root, bg=current_theme["bg"])

dashboard_frame.pack(pady=10)

dashboard1 = tk.Label(
    dashboard_frame,
    text="Portfolio Dashboard",
    font=("Arial", 16, "bold"),
    bg=current_theme["bg"],
    fg="yellow"
)

dashboard1.grid(row=0, column=0, padx=20)

# =========================================================
# INPUT FRAME
# =========================================================

input_frame = tk.Frame(root)

input_frame.pack(pady=10)

# STOCK

tk.Label(
    input_frame,
    text="Stock Symbol",
    font=("Arial", 12, "bold")
).grid(row=0, column=0, padx=10)

stock_entry = tk.Entry(input_frame, font=("Arial", 12))

stock_entry.grid(row=0, column=1)

# QUANTITY

tk.Label(
    input_frame,
    text="Quantity",
    font=("Arial", 12, "bold")
).grid(row=1, column=0, padx=10)

quantity_entry = tk.Entry(input_frame, font=("Arial", 12))

quantity_entry.grid(row=1, column=1)

# BUY PRICE

tk.Label(
    input_frame,
    text="Buy Price",
    font=("Arial", 12, "bold")
).grid(row=2, column=0, padx=10)

buy_entry = tk.Entry(input_frame, font=("Arial", 12))

buy_entry.grid(row=2, column=1)

# =========================================================
# SEARCH SECTION
# =========================================================

search_frame = tk.Frame(root)

search_frame.pack(pady=10)

tk.Label(
    search_frame,
    text="Search Stock",
    font=("Arial", 12, "bold")
).grid(row=0, column=0)

search_entry = tk.Entry(search_frame, font=("Arial", 12))

search_entry.grid(row=0, column=1, padx=10)

search_button = tk.Button(
    search_frame,
    text="Search",
    bg="orange",
    fg="black",
    command=search_stock
)

search_button.grid(row=0, column=2)

# =========================================================
# TABLE
# =========================================================

columns = (
    "Stock",
    "Quantity",
    "Buy Price",
    "Current Price",
    "Profit/Loss",
    "Growth %"
)

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:

    tree.heading(col, text=col)

    tree.column(col, width=170)

tree.pack(pady=20)

# =========================================================
# TOTAL LABEL
# =========================================================

total_label = tk.Label(
    root,
    text="Total Investment: $0",
    font=("Arial", 18, "bold"),
    bg=current_theme["bg"],
    fg="lightgreen"
)

total_label.pack()

# =========================================================
# BUTTONS
# =========================================================

button_frame = tk.Frame(root)

button_frame.pack(pady=15)

# ADD BUTTON

tk.Button(
    button_frame,
    text="Add Stock",
    width=15,
    bg="blue",
    fg="white",
    font=("Arial", 11, "bold"),
    command=add_stock
).grid(row=0, column=0, padx=10)

# SAVE BUTTON

tk.Button(
    button_frame,
    text="Save CSV",
    width=15,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold"),
    command=save_report
).grid(row=0, column=1, padx=10)

# PIE CHART

tk.Button(
    button_frame,
    text="Pie Chart",
    width=15,
    bg="purple",
    fg="white",
    font=("Arial", 11, "bold"),
    command=show_pie_chart
).grid(row=0, column=2, padx=10)

# BAR CHART

tk.Button(
    button_frame,
    text="Bar Chart",
    width=15,
    bg="brown",
    fg="white",
    font=("Arial", 11, "bold"),
    command=show_bar_chart
).grid(row=0, column=3, padx=10)

# PROFIT GRAPH

tk.Button(
    button_frame,
    text="Profit Graph",
    width=15,
    bg="darkred",
    fg="white",
    font=("Arial", 11, "bold"),
    command=show_profit_graph
).grid(row=0, column=4, padx=10)

# THEME BUTTON

tk.Button(
    button_frame,
    text="Toggle Theme",
    width=15,
    bg="black",
    fg="white",
    font=("Arial", 11, "bold"),
    command=toggle_theme
).grid(row=1, column=0, pady=10)

# CLEAR BUTTON

tk.Button(
    button_frame,
    text="Clear Data",
    width=15,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold"),
    command=clear_data
).grid(row=1, column=1, pady=10)

# EXIT BUTTON

tk.Button(
    button_frame,
    text="Exit",
    width=15,
    bg="gray",
    fg="white",
    font=("Arial", 11, "bold"),
    command=root.destroy
).grid(row=1, column=2, pady=10)

# =========================================================
# AVAILABLE STOCKS
# =========================================================

available_label = tk.Label(
    root,
    text="""
Available Stocks:
AAPL | TSLA | GOOG | AMZN | MSFT | META | NFLX | NVDA
AMD | INTC | BABA | UBER | ORCL | IBM | SONY
""",
    font=("Arial", 11, "bold"),
    bg=current_theme["bg"],
    fg="orange"
)

available_label.pack(pady=10)

# =========================================================
# FOOTER
# =========================================================

footer = tk.Label(
    root,
    text="Created using Python Tkinter + Matplotlib",
    font=("Arial", 10),
    bg=current_theme["bg"],
    fg="gray"
)

footer.pack(side=tk.BOTTOM, pady=10)

# =========================================================
# RUN APPLICATION
# =========================================================

root.mainloop()
