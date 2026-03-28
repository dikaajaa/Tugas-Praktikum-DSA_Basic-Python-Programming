# Soal 2 - Percabangan (If Statement)
# Program untuk menentukan kategori umur seseorang

# Meminta pengguna untuk menginput umur 
umur = int(input("Masukkan umur: "))

# Mengkategorikan umur yang telah diinput dan menampilkan output

if umur < 0:
    print("Umur tidak valid!")
elif 0 <= umur <= 12:
    print("Kategori: Anak-anak")
elif 13 <= umur <= 17:
    print("Kategori: Remaja")
elif 18 <= umur <= 35:
    print("Kategori: Dewasa")
else:
    print("Kategori: Dewasa Tua")
