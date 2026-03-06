import tkinter as tk
import json

root = tk.Tk()
root.title("Simple App")
root.geometry("300x200")

data = {}

with open('data.json','r') as f:
    data = json.load(f)

label = tk.Label(root, text="Hello, Tkinter!")
label.pack(pady=20)

rfid_example = tk.Entry(root)
rfid_example.pack(pady=20)

confirm_rfid = tk

root.mainloop()
