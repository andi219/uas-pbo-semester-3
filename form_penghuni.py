import tkinter as tk
from tkinter import ttk, messagebox


class FormPenghuni:
    def __init__(self, parent, db):
        self.parent = parent
        self.db = db
        self.selected_id = None
        self.old_no_kamar = None
        self.setup_ui()
        self.refresh_kamar_combo()
        self.load_data()

    def setup_ui(self):
        self.label_judul = tk.Label(
            self.parent,
            text="FORM INPUT DATA PENGHUNI",
            font=("Times New Roman", 17, "bold"),
            bg="#EBF3FA",
            fg="#000749",
        )
        self.label_judul.place(x=30, y=20)

        self.label_nama = tk.Label(self.parent, text="NAMA PENGHUNI", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_nama.place(x=30, y=70)
        self.entry_nama = tk.Entry(self.parent, width=38, font=("Arial", 10))
        self.entry_nama.place(x=170, y=70)

        self.label_alamat = tk.Label(self.parent, text="ALAMAT ASAL", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_alamat.place(x=30, y=105)
        self.entry_alamat = tk.Entry(self.parent, width=38, font=("Arial", 10))
        self.entry_alamat.place(x=170, y=105)

        self.label_nohp = tk.Label(self.parent, text="NOMOR HP", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_nohp.place(x=30, y=140)
        self.entry_nohp = tk.Entry(self.parent, width=38, font=("Arial", 10))
        self.entry_nohp.place(x=170, y=140)

        self.label_gender = tk.Label(self.parent, text="JENIS KELAMIN", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_gender.place(x=30, y=175)

        self.var_gender = tk.StringVar(value="PEREMPUAN")
        self.radio_laki = tk.Radiobutton(
            self.parent, text="LAKI-LAKI", variable=self.var_gender, value="LAKI-LAKI", bg="#EBF3FA", font=("Arial", 10)
        )
        self.radio_laki.place(x=170, y=175)

        self.radio_perempuan = tk.Radiobutton(
            self.parent, text="PEREMPUAN", variable=self.var_gender, value="PEREMPUAN", bg="#EBF3FA", font=("Arial", 10)
        )
        self.radio_perempuan.place(x=280, y=175)

        self.label_nokamar = tk.Label(self.parent, text="NOMOR KAMAR", bg="#EBF3FA", font=("Arial", 10, "bold"))
        self.label_nokamar.place(x=30, y=210)
        self.combo_nokamar = ttk.Combobox(self.parent, width=35, state="readonly", font=("Arial", 10))
        self.combo_nokamar.place(x=170, y=210)

        self.btn_simpan = tk.Button(
            self.parent, text="SIMPAN DATA", command=self.simpan_data,
            bg="#000749", fg="white", font=("Arial", 10, "bold"), width=16, pady=6
        )
        self.btn_simpan.place(x=30, y=255)

        self.btn_ubah = tk.Button(
            self.parent, text="UBAH DATA", command=self.ubah_data,
            bg="#043927", fg="white", font=("Arial", 10, "bold"), width=16, pady=6
        )
        self.btn_ubah.place(x=190, y=255)

        self.btn_hapus = tk.Button(
            self.parent, text="HAPUS DATA", command=self.hapus_data,
            bg="#990000", fg="white", font=("Arial", 10, "bold"), width=16, pady=6
        )
        self.btn_hapus.place(x=350, y=255)

        self.tabel_penghuni = ttk.Treeview(
            self.parent, columns=("id", "nama", "alamat", "no_hp", "gender", "kamar"), show="headings", height=9
        )
        self.tabel_penghuni.heading("id", text="ID")
        self.tabel_penghuni.heading("nama", text="NAMA PENGHUNI")
        self.tabel_penghuni.heading("alamat", text="ALAMAT")
        self.tabel_penghuni.heading("no_hp", text="NO HP")
        self.tabel_penghuni.heading("gender", text="GENDER")
        self.tabel_penghuni.heading("kamar", text="KAMAR")

        self.tabel_penghuni.column("id", width=40, anchor="center")
        self.tabel_penghuni.column("nama", width=180)
        self.tabel_penghuni.column("alamat", width=230)
        self.tabel_penghuni.column("no_hp", width=130, anchor="center")
        self.tabel_penghuni.column("gender", width=110, anchor="center")
        self.tabel_penghuni.column("kamar", width=90, anchor="center")

        self.tabel_penghuni.place(x=30, y=310)
        self.tabel_penghuni.bind("<<TreeviewSelect>>", self.on_select_row)

    def refresh_kamar_combo(self, include_kamar=None):
        rows = self.db.fetch_all("SELECT no_kamar FROM kamar WHERE status = 'KOSONG' ORDER BY no_kamar ASC")
        daftar_kamar = [r[0] for r in rows]
        if include_kamar and include_kamar not in daftar_kamar:
            daftar_kamar.insert(0, include_kamar)
        self.combo_nokamar["values"] = daftar_kamar

    def load_data(self):
        for item in self.tabel_penghuni.get_children():
            self.tabel_penghuni.delete(item)

        sql = """
            SELECT p.id_penghuni, p.nama, p.alamat, p.no_hp, p.gender, k.no_kamar
            FROM penghuni p
            JOIN kamar k ON p.id_kamar = k.id_kamar
            ORDER BY p.id_penghuni DESC
        """
        for row in self.db.fetch_all(sql):
            self.tabel_penghuni.insert("", tk.END, values=row)

    def on_select_row(self, event):
        selected = self.tabel_penghuni.selection()
        if not selected:
            return
        values = self.tabel_penghuni.item(selected[0], "values")
        self.selected_id = values[0]
        self.old_no_kamar = values[5]

        self.entry_nama.delete(0, tk.END)
        self.entry_nama.insert(0, values[1])

        self.entry_alamat.delete(0, tk.END)
        self.entry_alamat.insert(0, values[2])

        self.entry_nohp.delete(0, tk.END)
        self.entry_nohp.insert(0, values[3])

        self.var_gender.set(values[4])
        self.refresh_kamar_combo(include_kamar=values[5])
        self.combo_nokamar.set(values[5])

    def reset_form(self):
        self.selected_id = None
        self.old_no_kamar = None
        self.entry_nama.delete(0, tk.END)
        self.entry_alamat.delete(0, tk.END)
        self.entry_nohp.delete(0, tk.END)
        self.var_gender.set("PEREMPUAN")
        self.refresh_kamar_combo()
        self.combo_nokamar.set("")

    def simpan_data(self):
        nama = self.entry_nama.get()
        alamat = self.entry_alamat.get()
        no_hp = self.entry_nohp.get()
        gender = self.var_gender.get()
        no_kamar = self.combo_nokamar.get()

        if nama == "" or alamat == "" or no_hp == "" or no_kamar == "":
            messagebox.showwarning("Peringatan", "Lengkapi data penghuni!")
            return

        data_kamar = self.db.fetch_one("SELECT id_kamar FROM kamar WHERE no_kamar = %s", (no_kamar,))
        id_kamar = data_kamar[0]

        sql = "INSERT INTO penghuni (nama, id_kamar, alamat, no_hp, gender) VALUES (%s, %s, %s, %s, %s)"
        self.db.execute_query(sql, (nama, id_kamar, alamat, no_hp, gender))
        self.db.execute_query("UPDATE kamar SET status = 'TERISI' WHERE id_kamar = %s", (id_kamar,))

        messagebox.showinfo("Berhasil", "Data penghuni disimpan.")
        self.load_data()
        self.reset_form()

    def ubah_data(self):
        if not self.selected_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
            return

        nama = self.entry_nama.get()
        alamat = self.entry_alamat.get()
        no_hp = self.entry_nohp.get()
        gender = self.var_gender.get()
        no_kamar = self.combo_nokamar.get()

        kamar_baru = self.db.fetch_one("SELECT id_kamar FROM kamar WHERE no_kamar = %s", (no_kamar,))
        id_kamar_baru = kamar_baru[0]

        sql = """
            UPDATE penghuni
            SET nama = %s, alamat = %s, no_hp = %s, gender = %s, id_kamar = %s
            WHERE id_penghuni = %s
        """
        self.db.execute_query(sql, (nama, alamat, no_hp, gender, id_kamar_baru, self.selected_id))

        if self.old_no_kamar and self.old_no_kamar != no_kamar:
            self.db.execute_query("UPDATE kamar SET status = 'KOSONG' WHERE no_kamar = %s", (self.old_no_kamar,))
            self.db.execute_query("UPDATE kamar SET status = 'TERISI' WHERE id_kamar = %s", (id_kamar_baru,))

        messagebox.showinfo("Berhasil", "Data penghuni diubah.")
        self.load_data()
        self.reset_form()

    def hapus_data(self):
        if not self.selected_id:
            messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
            return

        data_kamar = self.db.fetch_one("SELECT id_kamar FROM penghuni WHERE id_penghuni = %s", (self.selected_id,))
        self.db.execute_query("DELETE FROM penghuni WHERE id_penghuni = %s", (self.selected_id,))
        if data_kamar:
            self.db.execute_query("UPDATE kamar SET status = 'KOSONG' WHERE id_kamar = %s", (data_kamar[0],))

        messagebox.showinfo("Berhasil", "Data penghuni dihapus.")
        self.load_data()
        self.reset_form()