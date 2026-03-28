# Soal 1 - Variabel dan Operasi  Dasar
# Program Menghitung Nilai Akhir Mahasiswa

# Meminta pengguna memasukkan 
nama = input("Masukkan Nama Mahasiswa: ")
tugas = float(input("Masukkan nilai Tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))

# Menghitung nilai akhir 
nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)

# Menentukan keterangan lulus
if nilai_akhir >= 60:
    keterangan = "Lulus"
else:
    keterangan = "Tidak Lulus"
    
# Menampilkan output
print("-" * 35)
print(f"Nama Mahasiswa : {nama}")
print(f"Niai Akhir     : {nilai_akhir:.2f}")
print(f"Keterangan     : {keterangan}")