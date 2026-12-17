
# Aplikasi Pengelolaan Kas dan Pengeluaran Kelompok

## Kelompok 7

Proyek Ujian Akhir Semester (UAS) Praktik Pemrograman
berbasis Team-Based Project (TBP).

## Deskripsi Aplikasi

Aplikasi ini dibuat menggunakan bahasa pemrograman Python
dengan konsep Object-Oriented Programming (OOP).

Aplikasi digunakan untuk mencatat pemasukan dan pengeluaran,
mengelola data transaksi, serta menghitung saldo kas kelompok.

Pengembangan aplikasi dilakukan secara kolaboratif
menggunakan Git dan GitHub.

## Fitur Aplikasi

1. Menambahkan pemasukan.
2. Menambahkan pengeluaran.
3. Menampilkan seluruh transaksi.
4. Mencari transaksi berdasarkan ID dan jenis.
5. Mengubah data transaksi.
6. Menghapus data transaksi.
7. Menghitung total pemasukan.
8. Menghitung total pengeluaran.
9. Menghitung saldo akhir.
10. Validasi input transaksi.

## Teknologi yang Digunakan

- Python
- Object-Oriented Programming (OOP)
- Dictionary Python
- Git
- GitHub
- Visual Studio Code

## Struktur Program

| File | Keterangan |
|---|---|
| main.py | Program utama dan integrasi |
| transaksi.py | Class Transaksi |
| manajemen_kas.py | Pengelolaan transaksi dan saldo |
| menu.py | Antarmuka dan interaksi pengguna |
| README.md | Dokumentasi aplikasi |
| .gitignore | Mengabaikan file sementara |

## Pembagian Tugas

| Anggota | Username GitHub | Tanggung Jawab |
|---|---|---|
| Developer 1 (Leader) | faidjr-pixel | Repository, integrasi, review, pengujian, dan rollback |
| Developer 2 | dyahwulandhari2007-tech | Class Transaksi dan validasi |
| Developer 3 | falinda31 | Class ManajemenKas, CRUD, dan saldo |
| Developer 4 | irfanpamunkas07-crypto | Class Menu dan interaksi pengguna |

## Cara Menjalankan Aplikasi

Pastikan Python dan Git sudah terinstal.

1. Clone repository.
2. Masuk ke folder proyek.
3. Jalankan program utama.

```bash
git clone https://github.com/faidjr-pixel/manajemen-kas-kelompok-7.git
cd manajemen-kas-kelompok-7
python main.py
```

## Pengujian Aplikasi

| No | Pengujian | Hasil |
|---|---|---|
| 1 | Tambah pemasukan | Berhasil |
| 2 | Tambah pengeluaran | Berhasil |
| 3 | Tampilkan seluruh transaksi | Berhasil |
| 4 | Pencarian berdasarkan ID | Berhasil |
| 5 | Pencarian berdasarkan jenis | Berhasil |
| 6 | Ubah transaksi | Berhasil |
| 7 | Hapus transaksi | Berhasil |
| 8 | Perhitungan saldo | Berhasil |
| 9 | Validasi ID duplikat | Berhasil |
| 10 | Validasi nominal negatif | Berhasil |
| 11 | Validasi nominal nol | Berhasil |
| 12 | Validasi nominal huruf | Berhasil |
| 13 | Validasi tanggal | Berhasil |
| 14 | Validasi pilihan menu | Berhasil |
| 15 | Keluar dari aplikasi | Berhasil |

## Kolaborasi Git dan GitHub

Pengembangan proyek menerapkan:

- Clone repository.
- Feature branch.
- Commit dan push.
- Pull Request.
- Code review.
- Merge branch.
- Sinkronisasi repository.
- Simulasi merge conflict.
- Rollback dan restore menggunakan Commit ID.

## Keterbatasan Aplikasi

Data transaksi disimpan menggunakan dictionary sehingga
data tidak tersimpan secara permanen setelah program ditutup.

## Kesimpulan

Aplikasi pengelolaan kas kelompok berhasil dikembangkan
menggunakan Python dan konsep OOP secara kolaboratif.

Berdasarkan 15 skenario pengujian, seluruh fitur yang diuji
berhasil berjalan sesuai dengan kebutuhan aplikasi.
<<<<<<< HEAD
Catatan uji konflik versi B
=======
Catatan uji konflik versi A
>>>>>>> fitur-a
