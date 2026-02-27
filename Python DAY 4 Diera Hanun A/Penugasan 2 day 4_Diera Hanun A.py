import tkinter as tk
from tkinter import messagebox

BIAYA_PER_JAM = 2000

def hitung_biaya():
    try:
        masuk = int(entry_masuk.get())
        keluar = int(entry_keluar.get())

        if keluar <= masuk:
            messagebox.showerror("Error", "Jam keluar harus lebih besar dari jam masuk!")
            return

        lama = keluar - masuk
        total = lama * BIAYA_PER_JAM

        hasil.set(f"Biaya: Rp {total:,}")

    except ValueError:
        messagebox.showerror("Error", "Masukkan jam dalam angka!")

root = tk.Tk()
root.title("Aplikasi Parkir")
root.geometry("300x200")

tk.Label(root, text="Jam Masuk").pack()
entry_masuk = tk.Entry(root)
entry_masuk.pack()

tk.Label(root, text="Jam Keluar").pack()
entry_keluar = tk.Entry(root)
entry_keluar.pack()

tk.Button(root, text="Hitung Biaya", command=hitung_biaya).pack(pady=10)

hasil = tk.StringVar()
hasil.set("Biaya: Rp 0")

tk.Label(root, textvariable=hasil).pack()

root.mainloop()