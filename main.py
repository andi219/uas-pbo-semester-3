import tkinter as tk
from database import Database
from form_kamar import FormKamar
from form_penghuni import FormPenghuni
from form_transaksi import FormTransaksi
from form_laporan import FormLaporan


class AplikasiKos:
    def __init__(self, root):
        self.root = root
        self.root.title("PENYEWAAN KAMAR KOST")
        self.root.geometry("920x600")
        self.root.configure(bg="#EBF3FA")
        self.root.resizable(False, False)
#untuk memulai penyambungan data base
        self.db = Database()

        self.setup_header()
        self.setup_container()
#untuk header 
    def setup_header(self):
        self.frame_header = tk.Frame(self.root, bg="#000749", height=65)
        self.frame_header.pack(fill="x")

        self.label_app = tk.Label(
            self.frame_header,
            text="PENYEWAAN KAMAR KOST",
            font=("Arial", 13, "bold"),
            bg="#000749",
            fg="white",
        )
        self.label_app.place(x=25, y=18)

        self.frame_menu = tk.Frame(self.root, bg="#D4E6F7", height=48)
        self.frame_menu.pack(fill="x")

        self.btn_menu_kamar = tk.Button(
            self.frame_menu,
            text="1. INPUT DATA KAMAR",
            command=self.buka_form_kamar,
            bg="white",
            fg="#000749",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            width=22,
            pady=5,
        )
        self.btn_menu_kamar.grid(row=0, column=0, padx=(25, 8), pady=8)

        self.btn_menu_penghuni = tk.Button(
            self.frame_menu,
            text="2. INPUT DATA PENGHUNI",
            command=self.buka_form_penghuni,
            bg="white",
            fg="#000749",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            width=22,
            pady=5,
        )
        self.btn_menu_penghuni.grid(row=0, column=1, padx=8, pady=8)

        self.btn_menu_transaksi = tk.Button(
            self.frame_menu,
            text="3. TRANSAKSI BAYAR",
            command=self.buka_form_transaksi,
            bg="white",
            fg="#000749",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            width=22,
            pady=5,
        )
        self.btn_menu_transaksi.grid(row=0, column=2, padx=8, pady=8)

        self.btn_menu_laporan = tk.Button(
            self.frame_menu,
            text="4. LAPORAN SEWA",
            command=self.buka_form_laporan,
            bg="white",
            fg="#000749",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            width=22,
            pady=5,
        )
        self.btn_menu_laporan.grid(row=0, column=3, padx=8, pady=8)


#countainer untuk bagian bentuk form
    def setup_container(self):
        self.frame_content = tk.Frame(self.root, bg="#EBF3FA")
        self.frame_content.pack(fill="both", expand=True)
#untuk menghapus data pada form 
    def clear_content(self):
        for widget in self.frame_content.winfo_children():
            widget.destroy()

#bagian tombol untuk memulai membentuk form
    def buka_form_kamar(self):
        self.clear_content()
        FormKamar(self.frame_content, self.db)

    def buka_form_penghuni(self):
        self.clear_content()
        FormPenghuni(self.frame_content, self.db)

    def buka_form_transaksi(self):
        self.clear_content()
        FormTransaksi(self.frame_content, self.db)

    def buka_form_laporan(self):
        self.clear_content()
        FormLaporan(self.frame_content, self.db)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKos(root)
    root.mainloop()