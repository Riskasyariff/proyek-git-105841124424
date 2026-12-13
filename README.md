# Kalkulator Interaktif

Proyek akhir praktikum Git: kalkulator menu terminal dengan validasi angka
dan riwayat perhitungan.

Penulis: Riska Amalia Putri  
NIM: 105841124424

## Menjalankan

Memerlukan Python 3.10 atau lebih baru. Tidak ada paket eksternal yang perlu
dipasang. Dari folder proyek:

```sh
python3 kalkulator.py
```

| Menu | Fungsi |
| --- | --- |
| 1 | Penjumlahan |
| 2 | Pengurangan |
| 3 | Perkalian |
| 4 | Pembagian |
| 5 | Tampilkan riwayat sesi |
| 0 | Keluar |

Pilih operasi, masukkan angka pertama dan kedua, lalu lihat hasilnya.
Contoh: menu `1`, angka `2.5`, dan angka `-1` menghasilkan `1.5`.
Pilih `5` untuk melihat `Tambah(2.5, -1.0) = 1.5`.

Input tidak valid akan diminta ulang. Gunakan titik untuk desimal, bukan koma.
Pembagi nol ditolak dengan pesan jelas; program kembali ke menu. NaN, infinity,
dan hasil yang melampaui rentang float ditolak. EOF atau Ctrl+C menutup program
dengan pesan. Riwayat hanya menyimpan hasil sukses selama satu sesi, tidak
disimpan ke disk. Perhitungan memakai float bawaan Python, bukan aritmetika uang
atau presisi desimal tak terbatas.

## Menguji

```sh
python3 -m unittest -v
```

Pengujian mencakup operasi negatif/desimal, menu tidak dikenal, input salah,
pembagi nol, nilai non-finite, overflow, interupsi, dan isolasi riwayat sesi.

## Proses Git

Setelah commit awal, seluruh perubahan masuk melalui PR yang menutup Issue.
Merge commit mempertahankan konteks integrasi; squash merapikan perubahan fokus.
PR riwayat dikembangkan pada clone kedua, berkonflik pada judul dengan PR
validasi, lalu diselesaikan lokal dengan mempertahankan kedua fitur.

## Transparansi

Pengerjaan dan review simulasi akun tunggal dibantu GitHub Copilot.
Riwayat ini bukan bukti pengerjaan mandiri tanpa bantuan atau review independen.
