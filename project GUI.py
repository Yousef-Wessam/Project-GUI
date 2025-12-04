import tkinter as tk
def red():
    root.config(bg="red")

def blue():
    root.config(bg="blue")

def green():
    root.config(bg="green")

root = tk.Tk()
root.geometry("200x150")

tk.Button(root, text="RED", command=red).pack(fill="x")
tk.Button(root, text="BLUE", command=blue).pack(fill="x")
tk.Button(root, text="GREEN", command=green).pack(fill="x")

root.mainloop()





