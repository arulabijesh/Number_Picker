import tkinter as tk
import numpy as np
import random

class NumberWheelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Wheel")
        self.canvas = tk.Canvas(root, width=300, height=300)
        self.canvas.pack()

        # Initialize numbers
        self.original_numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
        self.numbers = self.original_numbers.copy()

        # Create buttons
        self.pick_button = tk.Button(root, text="Pick a Number", command=self.pick_number)
        self.pick_button.pack(side=tk.LEFT, padx=10, pady=10)

        self.reset_button = tk.Button(root, text="Reset", command=self.reset_numbers)
        self.reset_button.pack(side=tk.RIGHT, padx=10, pady=10)

        # Draw initial circle of numbers
        self.draw_numbers()

    def draw_numbers(self):
        self.canvas.delete("all")
        num_count = len(self.numbers)
        radius = 100
        center_x, center_y = 150, 150

        for i, num in enumerate(self.numbers):
            angle = (360 / num_count) * i
            x = center_x + radius * np.cos(np.radians(angle))
            y = center_y + radius * np.sin(np.radians(angle))
            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill="#6fa8dc")
            self.canvas.create_text(x, y, text=str(num), fill="white", font=("Arial", 12, "bold"))

    def pick_number(self):
        if len(self.numbers) > 0:
            picked_number = random.choice(self.numbers)
            tk.messagebox.showinfo("Picked Number", f"You Picked: {picked_number}")
            self.numbers = np.delete(self.numbers, np.where(self.numbers == picked_number))
            self.draw_numbers()
        else:
            tk.messagebox.showwarning("No Numbers Left", "No more numbers to pick!")

    def reset_numbers(self):
        self.numbers = self.original_numbers.copy()
        self.draw_numbers()

# Initialize Tkinter
root = tk.Tk()
app = NumberWheelApp(root)
root.mainloop()
