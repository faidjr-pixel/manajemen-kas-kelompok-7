class Menu:
    def _init_(self, manajemen_kas):
        self.kas = manajemen_kas

    def tampilkan_header(self, judul):
        print("\n" + "=" * 45)
        print(judul.center(45))
        print("=" * 45)

    def rupiah(self, nominal):
        return "Rp " + f"{nominal:,}".replace(",", ".")

    def input_nominal(self, pesan):
        while True:
            try:
                nominal = int(input(pesan))

                if nominal <= 0:
                    print("[!] Nominal harus lebih besar dari 0!")
                else:
                    return nominal

            except ValueError:
                print("[!] Masukkan angka yang valid!")

    def jalankan(self):
        while True:
            self.tampilkan_header(
                "APLIKASI PENGELOLAAN KAS KELOMPOK"
            )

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
                self.menu_tambah("pemasukan")

            elif pilihan == "2":
                self.menu_tambah("pengeluaran")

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
                print("\nTerima kasih telah menggunakan aplikasi!")
                break

            else:
                print("[!] Pilihan tidak valid.")

    def menu_tambah(self, jenis):
        self.tampilkan_header(
            f"TAMBAH TRANSAKSI {jenis.upper()}"
        )

        id_transaksi = input("ID Transaksi: ").strip()
        tanggal = input("Tanggal (YYYY-MM-DD): ").strip()
        keterangan = input("Keterangan: ").strip()
        nominal = self.input_nominal("Nominal (Rp): ")

        try:
            transaksi = Transaksi(
                id_transaksi,
                tanggal,
                keterangan,
                jenis,
                nominal
            )

            if self.kas.tambah(transaksi):
                print("[+] Transaksi berhasil ditambahkan.")
            else:
                print("[!] ID transaksi sudah terdaftar.")

        except ValueError as error:
            print("[!] Input tidak valid:", error)

    def tampilkan_daftar(self, daftar):
        if not daftar:
            print("[!] Tidak ada transaksi.")
            return

        for transaksi in daftar:
            print(transaksi.tampilkan_info())

    def menu_tampilkan(self):
        self.tampilkan_header("DAFTAR SELURUH TRANSAKSI")

        daftar = self.kas.tampilkan()
        self.tampilkan_daftar(daftar)

    def menu_cari(self):
        self.tampilkan_header("CARI TRANSAKSI")

        print("1. ID Transaksi")
        print("2. Jenis Transaksi")

        opsi = input("Pilih opsi (1/2): ").strip()

        if opsi == "1":
            kata_kunci = input("Masukkan ID: ").strip()

        elif opsi == "2":
            kata_kunci = input(
                "Jenis (pemasukan/pengeluaran): "
            ).strip()

        else:
            print("[!] Opsi tidak valid.")
            return

        hasil = self.kas.cari(kata_kunci)
        self.tampilkan_daftar(hasil)

    def menu_ubah(self):
        self.tampilkan_header("UBAH DATA TRANSAKSI")

        id_ubah = input("ID transaksi: ").strip()…
