from datetime import date


class Transaksi:
    def __init__(self, id_transaksi, tanggal,
                 keterangan, jenis, nominal):
        id_transaksi = id_transaksi.strip().upper()
        keterangan = keterangan.strip()
        jenis = jenis.strip().lower()

        if not id_transaksi:
            raise ValueError("ID transaksi tidak boleh kosong")
        if not keterangan:
            raise ValueError("Keterangan tidak boleh kosong")
        if jenis not in ("pemasukan", "pengeluaran"):
            raise ValueError("Jenis transaksi tidak valid")
        if type(nominal) is not int or nominal <= 0:
            raise ValueError("Nominal harus lebih besar dari nol")

        date.fromisoformat(tanggal)

        self.id_transaksi = id_transaksi
        self.tanggal = tanggal
        self.keterangan = keterangan
        self.jenis = jenis
        self.nominal = nominal

    def tampilkan_info(self):
        rupiah = f"{self.nominal:,}".replace(",", ".")
        return (
            f"{self.id_transaksi} | "
            f"{self.tanggal} | "
            f"{self.keterangan} | "
            f"{self.jenis.capitalize()} | "
            f"Rp {rupiah}"
        )
if __name__ == "__main__":
    transaksi = Transaksi(
            "TR001", "2026-12-09", "Iuran anggota",
            "pemasukan", 500000
    )
    print(transaksi.tampilkan_info())