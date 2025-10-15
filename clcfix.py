import os
import time
import math

# Warna agar tampil menarik di terminal
class Warna:
    MERAH = '\033[91m'
    HIJAU = '\033[92m'
    KUNING = '\033[93m'
    BIRU = '\033[94m'
    UNGU = '\033[95m'
    CYAN = '\033[96m'
    RESET = '\033[0m'

def loading(teks="Menghitung"):
    """Animasi loading singkat"""
    for i in range(3):
        print(f"{Warna.KUNING}{teks}{'.' * (i + 1)}{Warna.RESET}", end="\r")
        time.sleep(0.4)
    print(" " * 20, end="\r")

def menu():
    """Menampilkan menu utama"""
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{Warna.CYAN}===============================")
    print(f"     KALKULATOR PYTHON PRO    ")
    print(f"==============================={Warna.RESET}")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (×)")
    print("4. Pembagian (÷)")
    print("5. Pangkat (**)")
    print("6. Akar (√)")
    print("7. Lihat History")
    print("8. Keluar")
    print(f"{Warna.CYAN}===============================\n{Warna.RESET}")

def kalkulator():
    """Program utama kalkulator"""
    history = []

    while True:
        menu()
        pilihan = input(f"{Warna.UNGU}Pilih operasi (1-8): {Warna.RESET}").strip()

        # Keluar
        if pilihan == "8":
            print(f"{Warna.HIJAU}Terima kasih sudah menggunakan Kalkulator Pro!{Warna.RESET}")
            break

        # History
        elif pilihan == "7":
            os.system("cls" if os.name == "nt" else "clear")
            print(f"{Warna.CYAN}======= HISTORY PERHITUNGAN ======={Warna.RESET}")
            if not history:
                print(f"{Warna.KUNING}Belum ada history.{Warna.RESET}")
            else:
                for item in history:
                    print(f"{Warna.HIJAU}{item}{Warna.RESET}")
            print(f"{Warna.CYAN}==================================={Warna.RESET}\n")
            input(f"{Warna.KUNING}Tekan Enter untuk kembali ke menu...{Warna.RESET}")
            continue

        # Cek valid
        elif pilihan not in ["1", "2", "3", "4", "5", "6"]:
            print(f"{Warna.MERAH}Pilihan tidak valid!{Warna.RESET}")
            time.sleep(1.2)
            continue

        # Input angka sesuai operasi
        try:
            if pilihan == "6":  # akar
                a = float(input("Masukkan angka: "))
                b = None
            else:
                a = float(input("Masukkan angka pertama: "))
                b = float(input("Masukkan angka kedua: "))
        except ValueError:
            print(f"{Warna.MERAH}Input harus berupa angka!{Warna.RESET}")
            time.sleep(1.5)
            continue

        # Proses perhitungan
        loading()
        hasil = None
        teks_hasil = ""

        if pilihan == "1":
            hasil = a + b
            teks_hasil = f"{a} + {b} = {hasil}"
        elif pilihan == "2":
            hasil = a - b
            teks_hasil = f"{a} - {b} = {hasil}"
        elif pilihan == "3":
            hasil = a * b
            teks_hasil = f"{a} × {b} = {hasil}"
        elif pilihan == "4":
            if b == 0:
                print(f"{Warna.MERAH}Error: Tidak bisa dibagi dengan nol!{Warna.RESET}")
                time.sleep(1.5)
                continue
            hasil = a / b
            teks_hasil = f"{a} ÷ {b} = {hasil}"
        elif pilihan == "5":
            hasil = a ** b
            teks_hasil = f"{a} ** {b} = {hasil}"
        elif pilihan == "6":
            if a < 0:
                print(f"{Warna.MERAH}Error: Tidak bisa menghitung akar bilangan negatif!{Warna.RESET}")
                time.sleep(1.5)
                continue
            hasil = math.sqrt(a)
            teks_hasil = f"√{a} = {hasil}"

        # Tampilkan hasil
        print(f"\n{Warna.HIJAU}Hasil: {teks_hasil}{Warna.RESET}\n")
        history.append(teks_hasil)
        input(f"{Warna.KUNING}Tekan Enter untuk melanjutkan...{Warna.RESET}")

if __name__ == "__main__":
    kalkulator()
