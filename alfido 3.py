import customtkinter as ctk
from tkinter import messagebox

class TemperatureConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌡️ Temperature Converter")
        self.root.geometry("450x400")
        ctk.set_appearance_mode("light")  
        ctk.set_default_color_theme("green")  

        # Header label
        self.header_label = ctk.CTkLabel(root, text="🌡️ Temperature Converter", font=("Segoe UI", 20, "bold"))
        self.header_label.pack(pady=20)

        # Input field
        self.temp_entry = ctk.CTkEntry(root, placeholder_text="Enter temperature", font=("Arial", 14), width=250)
        self.temp_entry.pack(pady=10)

        # From unit
        self.from_unit_label = ctk.CTkLabel(root, text="Convert From:", font=("Arial", 13))
        self.from_unit_label.pack(pady=(10, 2))
        self.from_unit = ctk.CTkOptionMenu(root, values=["Celsius", "Fahrenheit", "Kelvin"])
        self.from_unit.set("Celsius")
        self.from_unit.pack(pady=5)

        # To unit
        self.to_unit_label = ctk.CTkLabel(root, text="Convert To:", font=("Arial", 13))
        self.to_unit_label.pack(pady=(10, 2))
        self.to_unit = ctk.CTkOptionMenu(root, values=["Celsius", "Fahrenheit", "Kelvin"])
        self.to_unit.set("Fahrenheit")
        self.to_unit.pack(pady=5)

        # Convert button
        self.convert_button = ctk.CTkButton(root, text="Convert", font=("Arial", 14, "bold"),
                                            fg_color="#007ACC", hover_color="#005A9C",
                                            command=self.convert_temperature)
        self.convert_button.pack(pady=20)

        # Result label
        self.result_label = ctk.CTkLabel(root, text="", font=("Verdana", 15), text_color="#228B22")
        self.result_label.pack(pady=10)

        # Reset button
        self.reset_button = ctk.CTkButton(root, text="Reset", font=("Arial", 13),
                                          fg_color="#dc3545", hover_color="#c82333",
                                          command=self.reset_fields)
        self.reset_button.pack(pady=5)

    def convert_temperature(self):
        try:
            temp = float(self.temp_entry.get())
            from_unit = self.from_unit.get()
            to_unit = self.to_unit.get()

            if from_unit == to_unit:
                result = temp
            elif from_unit == "Celsius":
                result = self.from_celsius(temp, to_unit)
            elif from_unit == "Fahrenheit":
                result = self.from_fahrenheit(temp, to_unit)
            elif from_unit == "Kelvin":
                result = self.from_kelvin(temp, to_unit)

            self.result_label.configure(
                text=f"{round(temp, 2)}°{from_unit[0]} = {round(result, 2)}°{to_unit[0]}"
            )

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")

    def from_celsius(self, temp, to_unit):
        if to_unit == "Fahrenheit":
            return (temp * 9/5) + 32
        elif to_unit == "Kelvin":
            return temp + 273.15

    def from_fahrenheit(self, temp, to_unit):
        if to_unit == "Celsius":
            return (temp - 32) * 5/9
        elif to_unit == "Kelvin":
            return (temp - 32) * 5/9 + 273.15

    def from_kelvin(self, temp, to_unit):
        if to_unit == "Celsius":
            return temp - 273.15
        elif to_unit == "Fahrenheit":
            return (temp - 273.15) * 9/5 + 32

    def reset_fields(self):
        self.temp_entry.delete(0, 'end')
        self.result_label.configure(text="")
        self.from_unit.set("Celsius")
        self.to_unit.set("Fahrenheit")


# Run the app
if __name__ == "__main__":
    root = ctk.CTk()
    app = TemperatureConverterApp(root)
    root.mainloop()
