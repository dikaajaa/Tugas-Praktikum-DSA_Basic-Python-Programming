# Soal 3 - Perulangan (Loop)
# Program untuk menampilkan bilangan genap dari 1 hingga 50 dan menghitung jumlah totalnya

total = 0

# Menggunakan range(start, stop, step)
for i in range(2, 51, 2):
    print(i)
    total += i
    
print("-----------------")
print(f"Jumlah total: {total}")