print("\n=== 1 program dasar ===")
for i in range (1, 6):
    print("bilangan:", i)
    
print("\n=== 2 modifikasi ==")

x=2
y=6

print(f"Nilai x = {x}")
print(f"Nilai y = {y}")
print("." * 35)

print(f"=== BAGIAN 1 : BILANGAN 1 SAMPAI {10+x}BILANGAN KELIPATAN 2===")
for i in range (1,(10+ x) + 1):
    print (i,end="")
    print("\n")
    print("-" * 3)
    
print(f"=== BAGIAN 2 : {5+y} BILANGAN KELIPATAN 2 ===")
batas_akhir_kelipatan = 2 * (5+ y)
for i in range (2,batas_akhir_kelipatan+ 1, 2):
    print(i, end="")
    print("\n")
    print("-" * 3)

print(f"=== BAGIAN 3 : HITUNG MUNDUR DARI {10 + x} SAMPAI 1 ===")
for i in range(10 + x, 0, -1):
    print(i, end="")
    print("."*1)