# Parameter sesuai NPM
x = 2
z = 3

total_belanja = 0
jumlah_transaksi = 0

persen_diskon = 5 - x
batas_diskon = 50000 + z * 1000

print("=== MINI SISTEM KASIR KANTIN ===")
print("Persentase diskon:", persen_diskon, "%")
print("Batas diskon: Rp", batas_diskon)

while True:
    print("\n--- DAFTAR MENU ---")
    print("1. Nasi Goreng - Rp12.000")
    print("2. Mie Goreng  - Rp10.000")
    print("3. Es Teh      - Rp3.000")
    print("4. Es Jeruk    - Rp5.000")
    print("0. Selesai")

    pilihan = int(input("Pilih menu: "))

    if pilihan == 0:
        break

    elif pilihan == 1:
        nama_menu = "Nasi Goreng"
        harga = 12000

    elif pilihan == 2:
        nama_menu = "Mie Goreng"
        harga = 10000

    elif pilihan == 3:
        nama_menu = "Es Teh"
        harga = 3000

    elif pilihan == 4:
        nama_menu = "Es Jeruk"
        harga = 5000

    else:
        print("Pilihan menu tidak tersedia!")
        continue

    jumlah = int(input("Jumlah pembelian: "))

    if jumlah < 1:
        print("Jumlah pembelian harus minimal 1!")
        continue

    subtotal = harga * jumlah

    total_belanja = total_belanja + subtotal
    jumlah_transaksi = jumlah_transaksi + 1

    print("Menu:", nama_menu)
    print("Subtotal: Rp", subtotal)


# Perhitungan diskon setelah keluar dari while
if total_belanja >= batas_diskon:
    diskon = total_belanja * persen_diskon // 100
else:
    diskon = 0

total_bayar = total_belanja - diskon

print("\n===== STRUK PEMBELIAN =====")
print("Jumlah transaksi:", jumlah_transaksi)
print("Total belanja   : Rp", total_belanja)
print("Diskon          : Rp", diskon)
print("Total bayar     : Rp", total_bayar)

print("\nTerima kasih telah berbelanja!")