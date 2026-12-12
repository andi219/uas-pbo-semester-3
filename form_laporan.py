import tkinter as tk
from tkinter import ttk, messagebox
import qrcode
from PIL import ImageTk


class FormLaporan:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.setup_ui()
        self.load_laporan()

    def setup_ui(self):
        self.label_judul = tk.Label(
            self.parent,
            text="LAPORAN PEMBAYARAN & SEWA KOS",
            font=("Times New Roman", 17, "bold"),
            bg="#EBF3FA",
            fg="#000749",
        )
        self.label_judul.place(x=30, y=20)

        self.tabel_laporan = ttk.Treeview(
            self.parent,
            columns=("id", "kamar", "nama", "no_hp", "bulan", "tgl", "nominal", "status"),
            show="headings",
            height=14,
        )
        self.tabel_laporan.heading("id", text="ID")
        self.tabel_laporan.heading("kamar", text="KAMAR")
        self.tabel_laporan.heading("nama", text="NAMA PENGHUNI")
        self.tabel_laporan.heading("no_hp", text="NO HP")
        self.tabel_laporan.heading("bulan", text="BULAN")
        self.tabel_laporan.heading("tgl", text="TGL BAYAR")
        self.tabel_laporan.heading("nominal", text="NOMINAL (Rp)")
        self.tabel_laporan.heading("status", text="STATUS")

        self.tabel_laporan.column("id", width=40, anchor="center")
        self.tabel_laporan.column("kamar", width=75, anchor="center")
        self.tabel_laporan.column("nama", width=170)
        self.tabel_laporan.column("no_hp", width=115, anchor="center")
        self.tabel_laporan.column("bulan", width=120, anchor="center")
        self.tabel_laporan.column("tgl", width=100, anchor="center")
        self.tabel_laporan.column("nominal", width=115, anchor="center")
        self.tabel_laporan.column("status", width=110, anchor="center")

        self.tabel_laporan.place(x=30, y=70)

        self.label_total_pemasukan = tk.Label(
            self.parent, text="TOTAL PEMASUKAN (LUNAS) : Rp 0", font=("Arial", 13, "bold"), bg="#EBF3FA", fg="#043927"
        )
        self.label_total_pemasukan.place(x=30, y=395)

        self.btn_qr = tk.Button(
            self.parent, text="GENERATE QR BUKTI BAYAR", command=self.generate_qr_bukti,
            bg="#0D6EFD", fg="white", font=("Arial", 10, "bold"), width=30, pady=8
        )
        self.btn_qr.place(x=575, y=390)

    def load_laporan(self):
        for item in self.tabel_laporan.get_children():
            self.tabel_laporan.delete(item)

        query = """
            SELECT b.id_bayar, k.no_kamar, p.nama, p.no_hp, b.bulan, b.tanggal_bayar, b.jumlah_bayar, b.status_bayar
            FROM pembayaran b
            JOIN penghuni p ON b.id_penghuni = p.id_penghuni
            JOIN kamar k ON p.id_kamar = k.id_kamar
            ORDER BY b.id_bayar DESC
        """
        rows = self.db.fetch_all(query)

        total_lunas = 0
        for row in rows:
            self.tabel_laporan.insert("", tk.END, values=row)
            if row[7] == "LUNAS":
                total_lunas += int(row[6])

        self.label_total_pemasukan.config(text=f"TOTAL PEMASUKAN (LUNAS) : Rp {total_lunas}")

    def generate_qr_bukti(self):
        selected = self.tabel_laporan.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih baris transaksi di tabel dulu!")
            return

        values = self.tabel_laporan.item(selected[0], "values")
        isi_qr = f"BUKTI BAYAR KOS | ID:{values[0]} | Kamar:{values[1]} | Nama:{values[2]} | Bulan:{values[4]} | Rp {values[6]} | {values[7]}"

        qr_img = qrcode.make(isi_qr).resize((240, 240))

        popup = tk.Toplevel(self.parent)
        popup.title("QR Bukti Pembayaran")
        popup.geometry("320x340")
        popup.configure(bg="white")

        photo = ImageTk.PhotoImage(qr_img)
        lbl_img = tk.Label(popup, image=photo, bg="white")
        lbl_img.image = photo
        lbl_img.pack(pady=20)

        tk.Label(popup, text=f"{values[2]} - {values[4]} ({values[7]})", bg="white", font=("Arial", 10, "bold")).pack()