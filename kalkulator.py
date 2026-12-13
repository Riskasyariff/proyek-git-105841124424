from operasi import kurang, tambah

OPERASI = {"1": ("Tambah", tambah), "2": ("Kurang", kurang)}
JUDUL = "Kalkulator Interaktif"


def main():
    print(JUDUL)
    try:
        while True:
            for pilihan, (nama, _) in OPERASI.items():
                print(f"{pilihan}. {nama}")
            print("0. Keluar")
            pilihan = input("Pilih menu: ").strip()
            if pilihan == "0":
                print("Sampai jumpa.")
                return
            if pilihan not in OPERASI:
                print("Pilihan tidak tersedia.")
                continue
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            nama, fungsi = OPERASI[pilihan]
            print(f"Hasil {nama}: {fungsi(a, b)}")
    except (EOFError, KeyboardInterrupt):
        print("\nInput dihentikan. Program ditutup.")


if __name__ == "__main__":
    main()
