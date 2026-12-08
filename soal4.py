# Nama = Amdar Bora
# NIM = 22615022
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

antrean = ["Pani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

print("ANTREAN AWAL")
print(antrean)

antrean.append(nama_baru)
print("Setelah tambah di belakang:", antrean)

antrean.insert(0, nama_prioritas)
print("Setelah sisip di depan:", antrean)

dilayani = antrean.pop(0)
print("\n")
print("=" * 45)
print("Yang dilayani:", dilayani)
print("Sisa antrean:", antrean)
print("Jumlah tersisa:", len(antrean))
print("Dua nama terdepan:", antrean[:2])
print("=" * 45)