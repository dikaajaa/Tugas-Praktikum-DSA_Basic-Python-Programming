# Soal 5 - Fungsi (Function)

# Mendefinisikan fungsi hitung_luas_persegi
def hitung_luas_persegi(sisi):
    luas = sisi * sisi
    return luas

print("--- Program Menghitung Luas Persegi ---")

# try...except (opsional) untuk mencegah program error 
try:
    # Mengambil input dan mengubahnya menjadi angka (float)
    input_sisi = float(input("Masukkan panjang sisi persegi: "))
    # Memanggil fungsi dan menyimpan hasilnya di variabel 'hasil'
    hasil = hitung_luas_persegi(input_sisi)
    # Menampilkan hasil
    print(f"Luas persegi dengan sisi {input_sisi} adalah {hasil}")
    
except ValueError:
    print("Error: Harap masukkan angka yang valid!")