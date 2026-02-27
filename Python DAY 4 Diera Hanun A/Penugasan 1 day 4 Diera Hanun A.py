import tkinter as tk
from tkinter import messagebox

def hitung_total():
    try:
        harga = int(entry_harga.get())
        qty = int(entry_qty.get())
        total = harga * qty
        label_total.config(text=f"Total: Rp {total:,}")
    except:
        messagebox.showerror("Error", "Masukkan angka yang benar!")

root = tk.Tk()
root.title("Program Kasir")
root.geometry("300x250")

tk.Label(root, text="Harga").pack()
entry_harga = tk.Entry(root)
entry_harga.pack()

tk.Label(root, text="Kuantitas").pack()
entry_qty = tk.Entry(root)
entry_qty.pack()

tk.Button(root, text="Hitung Total", command=hitung_total).pack(pady=10)

label_total = tk.Label(root, text="Total: Rp 0")
label_total.pack()

root.mainloop()