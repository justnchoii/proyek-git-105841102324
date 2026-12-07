riwayat = []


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
            print("Input harus berupa angka!")


def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF VERSI UTAMA DAN REKAN ===")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Riwayat perhitungan")
    print("6. Keluar")


if __name__ == "__main__":
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan in ["1", "2", "3", "4"]:
            a = input_angka("Angka pertama: ")
            b = input_angka("Angka kedua: ")

            if pilihan == "1":
                hasil = tambah(a, b)
                operasi = "+"
            elif pilihan == "2":
                hasil = kurang(a, b)
                operasi = "-"
            elif pilihan == "3":
                hasil = kali(a, b)
                operasi = "*"
            else:
                hasil = bagi(a, b)
                operasi = "/"

            print("Hasil:", hasil)

            if not isinstance(hasil, str):
                riwayat.append(f"{a} {operasi} {b} = {hasil}")

        elif pilihan == "5":
            print("\n=== RIWAYAT PERHITUNGAN ===")
            if riwayat:
                for item in riwayat:
                    print(item)
            else:
                print("Belum ada riwayat.")

        elif pilihan == "6":
            print("Terima kasih!")
            break

        else:
            print("Pilihan tidak tersedia.")
