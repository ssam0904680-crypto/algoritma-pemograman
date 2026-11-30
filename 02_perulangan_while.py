angka = 1
while angka <= 10:
    print(angka)
    angka += 1
print("program selesai.")

# 1. Menyiapkan variabel awal (ganti nilai x dengan digit terakhir NPM Anda)
x = 8  
angka = 1
jumlah_tampil = 0

angka_lewati = x + 1
angka_berhenti = x + 10

print(f"x: {x}, angka_lewati: {angka_lewati}, angka_berhenti: {angka_berhenti}")
print("-" * 40)

# 2. Perulangan while mulai dari angka = 1
while True:
    # Berhenti sebelum angka_berhenti ditampilkan
    if angka == angka_berhenti:
        break
    
    # 3. Lewati angka_lewati
    if angka == angka_lewati:
        angka += 1
        continue
    
    # 4. Tampilkan angka lainnya dan perbarui counter
    print(angka)
    jumlah_tampil += 1
    angka += 1

# 5. Menampilkan hasil akhir setelah perulangan selesai
print("-" * 40)
print(f"Total angka yang ditampilkan (jumlah_tampil): {jumlah_tampil}")