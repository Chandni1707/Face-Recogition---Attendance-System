import tkinter as tk

root = tk.Tk()
root.title("Test Window")
root.geometry("300x200")

tk.Label(root, text="If you see this, Tkinter works!").pack(pady=50)

root.mainloop()