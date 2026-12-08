# Nama = Amdar Bora
# Nim = 22615022
# Kelas = A
# Prodi = Sistem dan Teknologi informasi
 
nama = input("masukkan nama : ")
nim = input("masukkan nim : ")
kelas = input("masukkan kelas : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n")
print("=" *54)
print("berikut bio data")
print(f"nama : {nama}")
print(f"nim : {nim}")
print(f"kelas  : {kelas}")
print(f"kode : {kode}")

