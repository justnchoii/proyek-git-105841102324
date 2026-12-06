def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")


if __name__ == "__main__":
    tampilkan_menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        a = float(input("Angka pertama: "))
        b = float(input("Angka kedua: "))
        print("Hasil:", tambah(a, b))
    elif pilihan == "2":
        a = float(input("Angka pertama: "))
        b = float(input("Angka kedua: "))
        print("Hasil:", kurang(a, b))
    elif pilihan == "5":
        print("Terima kasih!")
    else:
        print("Fitur belum tersedia.")
