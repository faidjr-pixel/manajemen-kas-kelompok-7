class ManajemenKas:

    def __init__(self):
        self.data = {}

    def tambah(self, transaksi):
        if transaksi.id_transaksi in self.data:
            return False
        
        self.data[transaksi.id_transaksi] = transaksi
        return True

    def tampilkan(self):
        return list(self.data.values())

    def cari(self, kata_kunci):
        kata_kunci = kata_kunci.strip().lower()

        return [
            transaksi
            for transaksi in self.data.values()
            if transaksi.id_transaksi.lower() == kata_kunci
            or transaksi.jenis == kata_kunci
        ]

    def ubah(self, id_transaksi, transaksi_baru):
        id_transaksi = id_transaksi.strip().upper()

        if id_transaksi not in self.data:
            return False

        if transaksi_baru.id_transaksi != id_transaksi:
            return False

        self.data[id_transaksi] = transaksi_baru
        return True
    
    def hapus(self, id_transaksi):
        id_transaksi = id_transaksi.strip().upper()

        if id_transaksi not in self.data:
            return False

        del self.data[id_transaksi]
        return True

    def total_pemasukan(self):
        return sum(
        transaksi.nominal
        for transaksi in self.data.values()
        if transaksi.jenis == "pemasukan"
        )

    def total_pengeluaran(self):
        return sum(
            transaksi.nominal
            for transaksi in self.data.values()
            if transaksi.jenis == "pengeluaran"
        )

    def hitung_saldo(self):
        return (
            self.total_pemasukan()
            - self.total_pengeluaran()
        )

if __name__ == "__main__":

    from types import SimpleNamespace

    kas = ManajemenKas()

    t1 = SimpleNamespace(
        id_transaksi="TR001",
        jenis="pemasukan",
        nominal=500000
    )

    t2 = SimpleNamespace(
        id_transaksi="TR002",
        jenis="pengeluaran",
        nominal=150000
    )

    print("==== PENGUJIAN MANAJEMEN KAS ===")

    print("Tambah TR001:", kas.tambah(t1))
    print("Tambah TR002:", kas.tambah(t2))
    print("Tambah duplikat:", kas.tambah(t1))
    print("Jumlah transaksi:", len(kas.tampilkan()))
    print("Cari TR001:", len(kas.cari("TR001")))
    print("Cari pengeluaran:", len(kas.cari("pengeluaran")))
    print("Total pemasukan:", kas.total_pemasukan())
    print("Total pengeluaran:", kas.total_pengeluaran())
    print("Saldo:", kas.hitung_saldo())

    t2_baru = SimpleNamespace(
        id_transaksi="TR002",
        jenis="pengeluaran",
        nominal=200000
    )

    print("Ubah TR002:", kas.ubah("TR002", t2_baru))
    print("Saldo setelah diubah:", kas.hitung_saldo())

    print("Hapus TR002:", kas.hapus("TR002"))
    print("Saldo akhir:", kas.hitung_saldo())
    print("Hapus lagi:", kas.hapus("TR002"))


