import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def perform_operation():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operator.get()

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return
            result = num1 / num2
        else:
            messagebox.showerror("Error", "Invalid operation")
            return

        result_label.config(text=f"Result: {result:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Create
app = tk.Tk()
app.title("Stylish Calculator")
app.geometry("350x320")
app.resizable(False, False)
app.configure(bg="#f5f5f5") 

style = ttk.Style()
style.configure("TLabel", font=("Helvetica", 12), background="#f5f5f5", foreground="#333")
style.configure("TButton", font=("Helvetica", 12, "bold"), padding=6)
style.configure("TEntry", font=("Helvetica", 12))
style.configure("TMenubutton", font=("Helvetica", 12))

# Input 
ttk.Label(app, text="Enter First Number:").pack(pady=(15, 5))
entry1 = ttk.Entry(app, width=30)
entry1.pack(pady=5)

ttk.Label(app, text="Enter Second Number:").pack(pady=5)
entry2 = ttk.Entry(app, width=30)
entry2.pack(pady=5)

# Operator 
ttk.Label(app, text="Choose Operation:").pack(pady=5)
operator = tk.StringVar(value="+")
operator_menu = ttk.OptionMenu(app, operator, "+", "+", "-", "*", "/")
operator_menu.pack(pady=5)

# Submit 
ttk.Button(app, text="Calculate", command=perform_operation).pack(pady=15)

# Result 
result_label = ttk.Label(app, text="Result: ", font=("Helvetica", 14, "bold"), foreground="#007acc")
result_label.pack(pady=10)

app.mainloop()
