import tkinter as tk
from tkinter import messagebox
import logging, decimal

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def income_popup(parent: tk.Tk) -> (decimal.Decimal|None):
    # Create popup window
    popup = tk.Toplevel(parent)
    popup.title("Income")
    popup.geometry("300x180")
    popup.resizable(False, False)

    # Income input frame
    input_frame = tk.Frame(popup)
    input_frame.pack(pady=15)

    # Label
    label = tk.Label(input_frame, text="Add to your income: ₦")
    label.pack(side=tk.LEFT, pady=10)

    # Number input
    number_entry = tk.Entry(input_frame)
    number_entry.pack(side=tk.LEFT, pady=5)
    number_entry.bind("<Return>", lambda _: ok())
    number_entry.focus_set()
    
    number = 0

    # OK button function
    def ok():
        nonlocal number
        value = number_entry.get()
        try:
            decimalValue = decimal.Decimal(value)
            if number >= 0:
                logging.info(f"Added ₦{value} to income")
            else:
                logging.info(f"Removed ₦{value[1:]} from income")
            popup.destroy()
            number = decimalValue
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!", parent=popup)
            popup.lift()

    # Button frame
    button_frame = tk.Frame(popup)
    button_frame.pack(pady=15)

    # OK button
    tk.Button(button_frame, text="OK", width=10,
              command=ok).pack(side="left", padx=5)

    # Cancel button
    tk.Button(button_frame, text="Cancel", width=10,
              command=popup.destroy).pack(side="left", padx=5)

    # Make popup modal
    popup.transient(parent)
    popup.grab_set()

    # Wait until popup closes
    parent.wait_window(popup)

    return number


if __name__ == "__main__":
    # Main window
    window = tk.Tk()
    window.title("Main Window")
    window.geometry("400x300")

    # Button to open popup
    tk.Button(window, text="Open Popup",
            command=lambda:income_popup(window)).pack(pady=50)

    window.mainloop()
