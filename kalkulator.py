def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: tidak bisa dibagi nol"
    return a / b


def input_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka! Coba lagi.")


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

    if pilihan in ["1", "2", "3", "4"]:
        a = input_angka("Angka pertama: ")
        b = input_angka("Angka kedua: ")

        if pilihan == "1":
            print("Hasil:", tambah(a, b))
        elif pilihan == "2":
            print("Hasil:", kurang(a, b))
        elif pilihan == "3":
            print("Hasil:", kali(a, b))
        elif pilihan == "4":
            print("Hasil:", bagi(a, b))

    elif pilihan == "5":
        print("Terima kasih!")
    else:
        print("Pilihan tidak tersedia.")
