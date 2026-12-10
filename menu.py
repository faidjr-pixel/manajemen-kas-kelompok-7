""" modul antarmuka menu console untuk aplikasi kas kelompok 7."""

class MenuKas:
def _init_(self, manajemen_kas):
        self.manajemen = manajemen_kas

    def tampilkan_header(self, judul):
        print("\n" + "=" * 45)
        print(f"{judul.center(45)}")
        print("=" * 45)

    def input_nominal(self, pesan):
        """Memastikan input nominal berupa angka valid dan lebih dari 0."""
        while True:
            try:
                nominal = float(input(pesan))
                if nominal <= 0:
                    print("[!] Error: Nominal harus lebih besar dari 0!")
                else:
                    return nominal
            except ValueError:
                print("[!] Error: Masukkan angka yang valid!")

    def jalankan(self):
        """Loop utama untuk menampilkan menu dan memproses pilihan pengguna."""
        while True:
            self.tampilkan_header("APLIKASI PENGELOLAAN KAS KELOMPOK")
            print("1. Tambah Pemasukan")
            print("2. Tambah Pengeluaran")
            print("3. Tampilkan Semua Transaksi")
            print("4. Cari Transaksi (ID / Jenis)")
            print("5. Ubah Transaksi")
            print("6. Hapus Transaksi")
            print("7. Ringkasan Saldo")
            print("0. Keluar")
            print("-" * 45)

            pilihan = input("Pilih menu (0-7): ").strip()

            if pilihan == "1":
                self.menu_tambah("Pemasukan")
            elif pilihan == "2":
                self.menu_tambah("Pengeluaran")
            elif pilihan == "3":
                self.menu_tampilkan()
            elif pilihan == "4":
                self.menu_cari()
            elif pilihan == "5":
                self.menu_ubah()
            elif pilihan == "6":
                self.menu_hapus()
            elif pilihan == "7":
                self.menu_ringkasan()
            elif pilihan == "0":
                print("\nTerima kasih telah menggunakan Aplikasi Kas Kelompok!")
                break
            else:
                print("\n[!] Pilihan tidak valid. Silakan pilih angka 0 sampai 7.")

    def menu_tambah(self, jenis):
        self.tampilkan_header(f"TAMBAH TRANSAKSI {jenis.upper()}")
        id_transaksi = input("Masukkan ID Transaksi (misal: TRX01): ").strip()
        if not id_transaksi:
            print("[!] ID Transaksi tidak boleh kosong!")
            return

        tanggal = input("Masukkan Tanggal (DD-MM-YYYY): ").strip()
        keterangan = input("Masukkan Keterangan: ").strip()
        nominal = self.input_nominal("Masukkan Nominal (Rp): ")

        self.manajemen.tambah_transaksi(
            id_transaksi=id_transaksi,
            tanggal=tanggal,
            jenis=jenis,
            keterangan=keterangan,
            nominal=nominal
        )

    def menu_tampilkan(self):
        self.tampilkan_header("DAFTAR SELURUH TRANSAKSI")
        self.manajemen.tampilkan_transaksi()

    def menu_cari(self):
        self.tampilkan_header("CARI TRANSAKSI")
        print("Cari berdasarkan:")
        print("1. ID Transaksi")
        print("2. Jenis Transaksi (Pemasukan / Pengeluaran)")
        opsi = input("Pilih opsi (1/2): ").strip()

        if opsi == "1":
            id_cari = input("Masukkan ID Transaksi: ").strip()
            self.manajemen.cari_transaksi(kata_kunci=id_cari, berdasarkan="id")
        elif opsi == "2":
            jenis_cari = input("Masukkan Jenis (Pemasukan/Pengeluaran): ").strip()
            self.manajemen.cari_transaksi(kata_kunci=jenis_cari, berdasarkan="jenis")
        else:
            print("[!] Opsi pencarian tidak valid.")

    def menu_ubah(self):
        self.tampilkan_header("UBAH DATA TRANSAKSI")
        id_ubah = input("Masukkan ID Transaksi yang akan diubah: ").strip()
        tanggal_baru = input("Masukkan Tanggal Baru (DD-MM-YYYY): ").strip()
        keterangan_baru = input("Masukkan Keterangan Baru: ").strip()
        nominal_baru = self.input_nominal("Masukkan Nominal Baru (Rp): ")

        self.manajemen.ubah_transaksi(
            id_transaksi=id_ubah,
            tanggal=tanggal_baru,
            keterangan=keterangan_baru,
            nominal=nominal_baru
        )

    def menu_hapus(self):
        self.tampilkan_header("HAPUS TRANSAKSI")
        id_hapus = input("Masukkan ID Transaksi yang akan dihapus: ").strip()
        konfirmasi = input(f"Yakin ingin menghapus transaksi '{id_hapus}'? (y/n): ").strip().lower()
        
        if konfirmasi == "y":
            self.manajemen.hapus_transaksi(id_hapus)
        else:
            print("[i] Penghapusan dibatalkan.")

    def menu_ringkasan(self):
        self.tampilkan_header("RINGKASAN SALDO KAS")
        self.manajemen.tampilkan_ringkasan_saldo()

