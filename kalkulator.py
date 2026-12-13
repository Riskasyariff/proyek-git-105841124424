import math

from operasi import bagi, kali, kurang, tambah

OPERASI = {
    "1": ("Tambah", tambah),
    "2": ("Kurang", kurang),
    "3": ("Kali", kali),
    "4": ("Bagi", bagi),
}
JUDUL = "Kalkulator Interaktif - Input Aman dan Riwayat"


def baca_angka(prompt):
    while True:
        try:
            angka = float(input(prompt))
        except ValueError:
            print("Input harus berupa angka. Gunakan titik untuk desimal.")
            continue
        if not math.isfinite(angka):
            print("Angka harus bernilai terbatas, bukan NaN atau infinity.")
            continue
        return angka


def main():
    riwayat = []
    print(JUDUL)
    try:
        while True:
            for pilihan, (nama, _) in OPERASI.items():
                print(f"{pilihan}. {nama}")
            print("5. Riwayat")
            print("0. Keluar")
            pilihan = input("Pilih menu: ").strip()
            if pilihan == "0":
                print("Sampai jumpa.")
                return
            if pilihan == "5":
                if not riwayat:
                    print("Riwayat masih kosong.")
                for nomor, catatan in enumerate(riwayat, 1):
                    print(f"{nomor}. {catatan}")
                continue
            if pilihan not in OPERASI:
                print("Pilihan tidak tersedia.")
                continue
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            nama, fungsi = OPERASI[pilihan]
            try:
                hasil = fungsi(a, b)
                if not math.isfinite(hasil):
                    raise ValueError("Hasil di luar rentang angka yang didukung.")
            except ValueError as error:
                print(f"Error: {error}")
                continue
            print(f"Hasil {nama}: {hasil}")
            riwayat.append(f"{nama}({a}, {b}) = {hasil}")
    except (EOFError, KeyboardInterrupt):
        print("\nInput dihentikan. Program ditutup.")


if __name__ == "__main__":
    main()
