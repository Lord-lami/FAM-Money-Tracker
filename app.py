
import tkinter as tk
import logging
import incomeInput as ii

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Create the main window
window = tk.Tk()
window.title("Four Buttons")
window.geometry("400x300")

income = 0

def change_income():
    global income
    diff = ii.income_popup(window)
    income += diff
    logging.info(f"Income is now ₦{income}")

# Create four buttons
button0 = tk.Button(window, text="Income", width=15, command=change_income)
button1 = tk.Button(window, text="Spend", width=15)
button2 = tk.Button(window, text="Save", width=15)
button3 = tk.Button(window, text="Grow", width=15)
button4 = tk.Button(window, text="Give", width=15)

# Arrange buttons in a grid
button0.pack(pady=10)
button1.pack(pady=10)
button2.pack(pady=10)
button3.pack(pady=10)
button4.pack(pady=10)
# button1.grid(row=0, column=0, padx=10, pady=10)
# button2.grid(row=0, column=1, padx=10, pady=10)
# button3.grid(row=1, column=0, padx=10, pady=10)
# button4.grid(row=1, column=1, padx=10, pady=10)

# Run the application
window.mainloop()
