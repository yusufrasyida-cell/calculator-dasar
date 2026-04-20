import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        # 2) Inisialisasi window utama
        self.root = root
        self.root.title("Kalkulator Dasar")

        # 3) Variabel untuk menyimpan input dan hasil
        self.input_var = tk.StringVar()
        self.result_var = tk.StringVar()

        # 4) Kotak input (Entry)
        self.entry = tk.Entry(root, textvariable=self.input_var, font=('Arial', 20), justify='right')
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipadx=10, ipady=10)

        # 5) Kotak hasil (Entry - Readonly)
        self.result_entry = tk.Entry(root, textvariable=self.result_var, font=('Arial', 20), justify='right', state='readonly')
        self.result_entry.grid(row=1, column=0, columnspan=4, padx=10, pady=10, ipadx=10, ipady=10)

        # 6) List tombol (Teks, Baris, Kolom)
        buttons = [
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('+', 5, 3),
            ('C', 6, 0)
        ]

        # 7) Membuat tombol secara otomatis menggunakan loop
        for (text, row, col) in buttons:
            button = tk.Button(root, text=text, font=('Arial', 18),
                               command=lambda t=text: self.on_click(t))
            button.grid(row=row, column=col, padx=5, pady=5, ipadx=20, ipady=20, sticky="nsew")

    # 8) Fungsi logika saat tombol diklik
    def on_click(self, char):
        if char == 'C':
            self.input_var.set("")
            self.result_var.set("")
        elif char == '=':
            try:
                # Mengambil ekspresi matematika dan menghitungnya
                result = eval(self.input_var.get())
                self.result_var.set(str(result))
            except Exception:
                self.result_var.set("Error")
        else:
            # Menambahkan angka atau simbol ke input yang sudah ada
            current = self.input_var.get()
            self.input_var.set(current + char)

# 9) Menjalankan program
if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()