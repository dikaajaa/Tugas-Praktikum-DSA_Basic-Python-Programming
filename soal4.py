# Soal 4 - List

# Membuat list kosong untuk menampung angka
angka_list = []

# Meminta user memasukkan 5 angka menggunakan loop
print("Masukkan 5 angka: ")
for i in range(5):
    angka = int(input(f"Angka ke-{i+1}: "))
    angka_list.append(angka)

# Melakukan perhitungan
nilai_terbesar = max(angka_list)
nilai_terkecil = min(angka_list)
rata_rata = sum(angka_list) / len(angka_list)

# Menampilkan hasil
print("\n----- Hasil -----")
print(f"Data angka     : {angka_list}")
print(f"Nilai terbesar : {nilai_terbesar}")
print(f"Nilai terkecil : {nilai_terkecil}")
print(f"Rata-rata      : {rata_rata}")