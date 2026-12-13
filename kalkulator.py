OPERASI = {}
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
            print("Pilihan tidak tersedia.")
    except (EOFError, KeyboardInterrupt):
        print("\nInput dihentikan. Program ditutup.")


if __name__ == "__main__":
    main()
