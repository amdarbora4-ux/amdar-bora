# Nama = Amdar Bora
# NIM = 22615022
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

# data1 = [("Ayu", 80, 90),("Budi", 75, 85),("Citra", 90, 88)]
data2 = [("Dinda", 100, 90),("Eko", 60, 70),("Fani", 85, 75)]
total =0

print("REKAP NILAI PRAKTIKUM")
print("-" * 54)
print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Nilai Akhir':>14}")
print("-" * 54)

for nama, tugas, kuis in data2:
    akhir = 0.6 * tugas + 0.4 * kuis
    total += akhir
    print(f"{nama:<10}{tugas:>8}{kuis:>8}{akhir:>14.2f}")
print("-" * 54)
print(f"Rata-rata nilai akhir: {total / len(data2):.2f}")