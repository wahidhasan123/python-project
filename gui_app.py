import tkinter as tk
from tkinter import messagebox

# Function to show a message when the button is clicked
def show_message():
    messagebox.showinfo("Greeting", "Hello, welcome to GUI programming!")

root = tk.Tk()
root.title("Simple GUI App")
root.geometry("300x200")

button = tk.Button(root, text="Click Me!", command=show_message, font=("Arial", 14))
button.pack(pady=50)

root.mainloop()
