# Soal 6 - Logika Algoritma
# Program menentukan suatu bilangan

import math

def cek_prima(angka):
    # Bilangan <= 1 bukan bilangan prima
    if angka <= 1:
        return False
    
    # Cek pembagi dari 2 sampai akar kuadrat angka
    # math.isqrt(angka) mengambil nilai bulat dari akar kuadrat
    for i in range(2, math.isqrt(angka) + 1):
        if angka % i == 0:
            return False # Jika habis dibagi, bukan prima
    
    return True # Jika tidak ada yang membagi habis, berarti prima

# Pengguna memasukkan input
bilangan = int(input("Masukkan sebuah angka: "))

# Menampilkan output
if cek_prima(bilangan):
    print(f"{bilangan} adalah Bilangan Prima")
else:
    print(f"{bilangan} BUKAN Bilangan Prima")