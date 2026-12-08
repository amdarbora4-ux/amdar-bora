# Nama = Amdar Bora
# NIM = 22615022
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

from pathlib import Path

peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"

lokasi = Path("peserta_praktikum.txt")

with open(lokasi, "w", encoding="utf-8") as file:
    for nama in peserta_awal:
        file.write(nama + "\n")

with open(lokasi, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

with open(lokasi, "r", encoding="utf-8") as file:
    isi = file.read()
print("ISI FILE peserta_praktikum.txt")
print(isi, end="")