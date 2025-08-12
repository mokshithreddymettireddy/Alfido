import customtkinter as ctk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Number Guessing Game")
        self.root.geometry("420x380")
        
        # CSS-like themes
        ctk.set_appearance_mode("light")  
        ctk.set_default_color_theme("green")  

        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        # Widgets with CSS-like styling
        self.label = ctk.CTkLabel(root, text="🎯 Guess a number between 1 and 100",
                                  font=("Segoe UI", 16, "bold"),
                                  text_color="#333333")
        self.label.pack(pady=12)

        self.entry = ctk.CTkEntry(root, font=("Consolas", 14),
                                  fg_color="#f0f0f0", text_color="#000", width=220,
                                  border_width=2, border_color="#008080")
        self.entry.pack(pady=8)

        self.result_label = ctk.CTkLabel(root, text="", font=("Verdana", 13), text_color="#444")
        self.result_label.pack(pady=5)

        self.hint_label = ctk.CTkLabel(root, text="", font=("Verdana", 12), text_color="blue")
        self.hint_label.pack(pady=5)

        self.guess_button = ctk.CTkButton(root, text="✅ Submit Guess", 
                                          font=("Helvetica", 13, "bold"),
                                          text_color="#fff", fg_color="#0066cc", 
                                          hover_color="#004c99", corner_radius=8,
                                          command=self.check_guess)
        self.guess_button.pack(pady=8)

        self.play_again_button = ctk.CTkButton(root, text="🔁 Play Again", 
                                               fg_color="#28a745", hover_color="#1e7e34",
                                               font=("Helvetica", 13, "bold"),
                                               text_color="#fff",
                                               command=self.reset_game, state="disabled")
        self.play_again_button.pack(pady=5)

        self.quit_button = ctk.CTkButton(root, text="❌ Quit", 
                                         fg_color="#dc3545", hover_color="#c82333",
                                         font=("Helvetica", 13),
                                         text_color="#fff", command=root.destroy)
        self.quit_button.pack(pady=5)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1

            if guess < 1 or guess > 100:
                messagebox.showwarning("Warning", "Please enter a number between 1 and 100.")
                return

            if guess < self.secret_number:
                self.result_label.configure(text="🔻 Too low! Try again.")
                self.hint_label.configure(text="📈 Hint: Try a higher number.")
            elif guess > self.secret_number:
                self.result_label.configure(text="🔺 Too high! Try again.")
                self.hint_label.configure(text="📉 Hint: Try a lower number.")
            else:
                self.result_label.configure(text=f"🎉 Correct! It was {self.secret_number}.")
                self.hint_label.configure(text=f"You got it in {self.attempts} attempts!")
                self.guess_button.configure(state="disabled")
                self.play_again_button.configure(state="normal")

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer.")

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, 'end')
        self.result_label.configure(text="")
        self.hint_label.configure(text="")
        self.guess_button.configure(state="normal")
        self.play_again_button.configure(state="disabled")


# Main execution
if __name__ == "__main__":
    root = ctk.CTk()
    game = NumberGuessingGame(root)
    root.mainloop()
