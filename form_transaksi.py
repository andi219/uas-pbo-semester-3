import tkinter as tk
from tkinter import ttk, messagebox


class FormTransaksi:
    BULAN_LIST = [
        "Januari 2026", "Februari 2026", "Maret 2026", "April 2026",
        "Mei 2026", "Juni 2026", "Juli 2026", "Agustus 2026",
        "September 2026", "Oktober 2026", "November 2026", "Desember 2026",
    ]

    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.selected_id = None
        self.penghuni_map = {}
        self.setup_ui()
        self.load_penghuni_combo()
        self.load_data()

    def setup_ui(self):
        self.label_judul = tk.Label(
            self.parent,
            text="FORM TRANSAKSI PEMBAYARAN SEWA KOS",
            font=("Times New Roman", 17, "bold"),
            bg="#EBF3FA",
            fg="#000749",
        )
        self.label_judul.place(x=30, y=20)

        self.label_penghuni = tk.Label(self.parent, text="PILIH PENGHUNI", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_penghuni.place(x=30, y=70)
        self.combo_penghuni = ttk.Combobox(self.parent, width=38, state="readonly", font=("Arial", 10))
        self.combo_penghuni.place(x=180, y=70)
        self.combo_penghuni.bind("<<ComboboxSelected>>", self.on_pilih_penghuni)

        self.label_nominal = tk.Label(self.parent, text="NOMINAL BAYAR (Rp)", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_nominal.place(x=30, y=105)
        self.entry_nominal = tk.Entry(self.parent, width=41, font=("Arial", 10))
        self.entry_nominal.place(x=180, y=105)

        self.label_bulan = tk.Label(self.parent, text="BULAN TAGIHAN", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_bulan.place(x=30, y=140)
        self.combo_bulan = ttk.Combobox(
            self.parent, width=38, values=self.BULAN_LIST, state="readonly", font=("Arial", 10)
        )
        self.combo_bulan.place(x=180, y=140)
        self.combo_bulan.set("Desember 2026")

        self.label_tanggal = tk.Label(self.parent, text="TANGGAL BAYAR", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_tanggal.place(x=30, y=175)
        self.entry_tanggal = tk.Entry(self.parent, width=41, font=("Arial", 10))
        self.entry_tanggal.place(x=180, y=175)
        self.entry_tanggal.insert(0, "2026-12-12")

        self.label_status = tk.Label(self.parent, text="STATUS BAYAR", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_status.place(x=30, y=210)

        self.var_status = tk.StringVar(value="LUNAS")
        self.radio_lunas = tk.Radiobutton(
            self.parent, text="LUNAS", variable=self.var_status, value="LUNAS", bg="#EBF3FA", font=("Arial", 10)
        )
        self.radio_lunas.place(x=180, y=210)

        self.radio_belum = tk.Radiobutton(
            self.parent, text="BELUM LUNAS", variable=self.var_status, value="BELUM LUNAS", bg="#EBF3FA", font=("Arial", 10)
        )
        self.radio_belum.place(x=270, y=210)

        self.btn_simpan = tk.Button(
            self.parent, text="SIMPAN TRANSAKSI", command=self.simpan_transaksi,
            bg="#000749", fg="white", font=("Arial", 10, "bold"), width=18, pady=6
        )
        self.btn_simpan.place(x=30, y=255)

        self.btn_ubah = tk.Button(
            self.parent, text="UBAH STATUS/DATA", command=self.ubah_transaksi,
            bg="#043927", fg="white", font=("Arial", 10, "bold"), width=18, pady=6
        )
        self.btn_ubah.place(x=205, y=255)

        self.btn_hapus = tk.Button(
            self.parent, text="HAPUS TRANSAKSI", command=self.hapus_transaksi,
            bg="#990000", fg="white", font=("Arial", 10, "bold"), width=18, pady=6
        )
        self.btn_hapus.place(x=380, y=255)

        self.tabel_transaksi = ttk.Treeview(
            self.parent, columns=("id", "penghuni", "kamar", "bulan", "tanggal", "nominal", "status"), show="headings", height=9
        )
        self.tabel_transaksi.heading("id", text="ID")
        self.tabel_transaksi.heading("penghuni", text="NAMA PENGHUNI")
        self.tabel_transaksi.heading("kamar", text="KAMAR")
        self.tabel_transaksi.heading("bulan", text="BULAN")
        self.tabel_transaksi.heading("tanggal", text="TGL BAYAR")
        self.tabel_transaksi.heading("nominal", text="NOMINAL (Rp)")
        self.tabel_transaksi.heading("status", text="STATUS")

        self.tabel_transaksi.column("id", width=40, anchor="center")
        self.tabel_transaksi.column("penghuni", width=180)
        self.tabel_transaksi.column("kamar", width=80, anchor="center")
        self.tabel_transaksi.column("bulan", width=130, anchor="center")
        self.tabel_transaksi.column("tanggal", width=110, anchor="center")
        self.tabel_transaksi.column("nominal", width=120, anchor="center")
        self.tabel_transaksi.column("status", width=120, anchor="center")

        self.tabel_transaksi.place(x=30, y=310)
        self.tabel_transaksi.bind("<<TreeviewSelect>>", self.on_select_row)

    def load_penghuni_combo(self):
        sql = """
            SELECT p.id_penghuni, p.nama, k.no_kamar, k.harga
            FROM penghuni p
            JOIN kamar k ON p.id_kamar = k.id_kamar
            ORDER BY p.nama ASC
        """
        rows = self.db.fetch_all(sql)
        self.penghuni_map.clear()
        labels = []
        for id_p, nama, no_kamar, harga in rows:
            label = f"{nama} - Kamar {no_kamar}"
            self.penghuni_map[label] = (id_p, harga)
            labels.append(label)
        self.combo_penghuni["values"] = labels

    def on_pilih_penghuni(self, event):
        label = self.combo_penghuni.get()
        if label in self.penghuni_map:
            _, harga = self.penghuni_map[label]
            self.entry_nominal.delete(0, tk.END)
            self.entry_nominal.insert(0, str(harga))

    def load_data(self):
        for item in self.tabel_transaksi.get_children():
            self.tabel_transaksi.delete(item)

        sql = """
            SELECT b.id_bayar, p.nama, k.no_kamar, b.bulan, b.tanggal_bayar, b.jumlah_bayar, b.status_bayar
            FROM pembayaran b
            JOIN penghuni p ON b.id_penghuni = p.id_penghuni
            JOIN kamar k ON p.id_kamar = k.id_kamar
            ORDER BY b.id_bayar DESC
        """
        for row in self.db.fetch_all(sql):
            self.tabel_transaksi.insert("", tk.END, values=row)

    def on_select_row(self, event):
        selected = self.tabel_transaksi.selection()
        if not selected:
            return
        values = self.tabel_transaksi.item(selected[0], "values")
        self.selected_id = values[0]

        target_label = f"{values[1]} - Kamar {values[2]}"
        if target_label in self.penghuni_map:
            self.combo_penghuni.set(target_label)

        self.combo_bulan.set(values[3])

        self.entry_tanggal.delete(0, tk.END)
        self.entry_tanggal.insert(0, values[4])

        self.entry_nominal.delete(0, tk.END)
        self.entry_nominal.insert(0, values[5])

        self.var_status.set(values[6])

    def reset_form(self):
        self.selected_id = None
        self.combo_penghuni.set("")
        self.entry_nominal.delete(0, tk.END)
        self.combo_bulan.set("Desember 2026")
        self.entry_tanggal.delete(0, tk.END)
        self.entry_tanggal.insert(0, "2026-12-12")
        self.var_status.set("LUNAS")

    def simpan_transaksi(self):
        label = self.combo_penghuni.get()
        nominal = self.entry_nominal.get()
        bulan = self.combo_bulan.get()
        tanggal = self.entry_tanggal.get()
        status = self.var_status.get()

        if label == "" or nominal == "" or bulan == "" or tanggal == "":
            messagebox.showwarning("Peringatan", "Lengkapi data transaksi!")
            return

        id_penghuni, _ = self.penghuni_map[label]
        sql = """
            INSERT INTO pembayaran (id_penghuni, bulan, tanggal_bayar, jumlah_bayar, status_bayar)
            VALUES (%s, %s, %s, %s, %s)
        """
        self.db.execute_query(sql, (id_penghuni, bulan, tanggal, nominal, status))
        messagebox.showinfo("Berhasil", "Transaksi disimpan.")
        self.load_data()
        self.reset_form()

    def ubah_transaksi(self):
        if not self.selected_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
            return

        label = self.combo_penghuni.get()
        nominal = self.entry_nominal.get()
        bulan = self.combo_bulan.get()
        tanggal = self.entry_tanggal.get()
        status = self.var_status.get()

        id_penghuni, _ = self.penghuni_map[label]
        sql = """
            UPDATE pembayaran
            SET id_penghuni = %s, bulan = %s, tanggal_bayar = %s, jumlah_bayar = %s, status_bayar = %s
            WHERE id_bayar = %s
        """
        self.db.execute_query(sql, (id_penghuni, bulan, tanggal, nominal, status, self.selected_id))
        messagebox.showinfo("Berhasil", "Transaksi diubah.")
        self.load_data()
        self.reset_form()

    def hapus_transaksi(self):
        if not self.selected_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
            return

        self.db.execute_query("DELETE FROM pembayaran WHERE id_bayar = %s", (self.selected_id,))
        messagebox.showinfo("Berhasil", "Transaksi dihapus.")
        self.load_data()
        self.reset_form()