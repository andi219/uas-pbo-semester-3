import tkinter as tk
from tkinter import ttk, messagebox


class FormKamar:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.selected_id = None
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        self.label_judul = tk.Label(
            self.parent,
            text="FORM INPUT DATA KAMAR",
            font=("Times New Roman", 17, "bold"),
            bg="#EBF3FA",
            fg="#000749",
        )
        self.label_judul.place(x=30, y=20)

        self.label_nokamar = tk.Label(self.parent, text="NOMOR KAMAR", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_nokamar.place(x=30, y=70)
        self.entry_nokamar = tk.Entry(self.parent, width=35, font=("Arial", 10))
        self.entry_nokamar.place(x=160, y=70)

        self.label_harga = tk.Label(self.parent, text="HARGA / BULAN", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_harga.place(x=30, y=110)
        self.entry_harga = tk.Entry(self.parent, width=35, font=("Arial", 10))
        self.entry_harga.place(x=160, y=110)

        self.label_status = tk.Label(self.parent, text="STATUS KAMAR", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_status.place(x=30, y=150)
        self.combo_status = ttk.Combobox(
            self.parent,
            width=32,
            values=["KOSONG", "TERISI"],
            state="readonly",
            font=("Arial", 10),
        )
        self.combo_status.place(x=160, y=150)
        self.combo_status.set("KOSONG")

        self.btn_simpan = tk.Button(
            self.parent, text="SIMPAN DATA", command=self.simpan_data,
            bg="#000749", fg="white", font=("Arial", 10, "bold"), width=16, pady=6
        )
        self.btn_simpan.place(x=30, y=200)

        self.btn_ubah = tk.Button(
            self.parent, text="UBAH DATA", command=self.ubah_data,
            bg="#043927", fg="white", font=("Arial", 10, "bold"), width=16, pady=6
        )
        self.btn_ubah.place(x=190, y=200)

        self.btn_hapus = tk.Button(
            self.parent, text="HAPUS DATA", command=self.hapus_data,
            bg="#990000", fg="white", font=("Arial", 10, "bold"), width=16, pady=6
        )
        self.btn_hapus.place(x=350, y=200)

        self.tabel_kamar = ttk.Treeview(
            self.parent, columns=("id", "nomor", "harga", "status"), show="headings", height=10
        )
        self.tabel_kamar.heading("id", text="ID")
        self.tabel_kamar.heading("nomor", text="NOMOR KAMAR")
        self.tabel_kamar.heading("harga", text="HARGA SEWA (Rp)")
        self.tabel_kamar.heading("status", text="STATUS")

        self.tabel_kamar.column("id", width=60, anchor="center")
        self.tabel_kamar.column("nomor", width=180, anchor="center")
        self.tabel_kamar.column("harga", width=220, anchor="center")
        self.tabel_kamar.column("status", width=160, anchor="center")

        self.tabel_kamar.place(x=30, y=260)
        self.tabel_kamar.bind("<<TreeviewSelect>>", self.on_select_row)

    def load_data(self):
        for item in self.tabel_kamar.get_children():
            self.tabel_kamar.delete(item)

        rows = self.db.fetch_all("SELECT id_kamar, no_kamar, harga, status FROM kamar ORDER BY no_kamar ASC")
        for row in rows:
            self.tabel_kamar.insert("", tk.END, values=row)

    def on_select_row(self, event):
        selected = self.tabel_kamar.selection()
        if not selected:
            return
        values = self.tabel_kamar.item(selected[0], "values")
        self.selected_id = values[0]

        self.entry_nokamar.delete(0, tk.END)
        self.entry_nokamar.insert(0, values[1])

        self.entry_harga.delete(0, tk.END)
        self.entry_harga.insert(0, values[2])

        self.combo_status.set(values[3])

    def reset_form(self):
        self.selected_id = None
        self.entry_nokamar.delete(0, tk.END)
        self.entry_harga.delete(0, tk.END)
        self.combo_status.set("KOSONG")

    def simpan_data(self):
        no_kamar = self.entry_nokamar.get()
        harga = self.entry_harga.get()
        status = self.combo_status.get()

        if no_kamar == "" or harga == "" or status == "":
            messagebox.showwarning("Peringatan", "Lengkapi data kamar!")
            return

        sql = "INSERT INTO kamar (no_kamar, harga, status) VALUES (%s, %s, %s)"
        self.db.execute_query(sql, (no_kamar, harga, status))
        messagebox.showinfo("Berhasil", "Data kamar disimpan.")
        self.load_data()
        self.reset_form()

    def ubah_data(self):
        if not self.selected_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
            return

        no_kamar = self.entry_nokamar.get()
        harga = self.entry_harga.get()
        status = self.combo_status.get()

        sql = "UPDATE kamar SET no_kamar = %s, harga = %s, status = %s WHERE id_kamar = %s"
        self.db.execute_query(sql, (no_kamar, harga, status, self.selected_id))
        messagebox.showinfo("Berhasil", "Data kamar diubah.")
        self.load_data()
        self.reset_form()

    def hapus_data(self):
        if not self.selected_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
            return

        self.db.execute_query("DELETE FROM kamar WHERE id_kamar = %s", (self.selected_id,))
        messagebox.showinfo("Berhasil", "Data kamar dihapus.")
        self.load_data()
        self.reset_form()