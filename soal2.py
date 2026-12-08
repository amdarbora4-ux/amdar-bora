# Nama = Amdar Bora 
# Nim = 22615022
# Kelas = A
# Prodi = Sistem dan Teknologi informasi

print("=" * 54)
print("List Barang :")
print("1 = paket kabel, dengan harga Rp 25000")
print("2 = paket sensor, dengan harga Rp 37500.50")
pilihan = input("pilih barang yg anda mau beli :")
print("=" * 54)
jumlah = float(input("masukkan jumlah barang : "))
print("\n")


if pilihan == "1":
    produk1 = ("paket kabel", 25000)
    subtotal = produk1[-1] * jumlah

    if subtotal >= 150000:
        diskon = 0.10 * subtotal

    else:
        diskon = 0
    

elif pilihan == "2":
    produk2 = ("paket sensor", 37500.50)
    subtotal = produk2[-1] * jumlah

    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    
    else:
        diskon = 0
      
bayar = subtotal - diskon
print("=" *54)
print(f"{'Subtotal'.ljust(20)} : Rp {f'{subtotal:.2f}':>15}")
print(f"{'Persentase diskon'.ljust(20)} : Rp {f'{diskon:.2f}':>15}")
print(f"{'Total pembayaran'.ljust(20)} : Rp {f'{bayar:.2f}':>15}")
print("-" *54)


