from operasi import bagi, kali, kurang, tambah

OPERASI = {
    "1": ("Tambah", tambah),
    "2": ("Kurang", kurang),
    "3": ("Kali", kali),
    "4": ("Bagi", bagi),
}
JUDUL = "Kalkulator Interaktif - Riwayat"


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
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            nama, fungsi = OPERASI[pilihan]
            try:
                hasil = fungsi(a, b)
            except ValueError as error:
                print(f"Error: {error}")
                continue
            print(f"Hasil {nama}: {hasil}")
            riwayat.append(f"{nama}({a}, {b}) = {hasil}")
    except (EOFError, KeyboardInterrupt):
        print("\nInput dihentikan. Program ditutup.")


if __name__ == "__main__":
    main()
