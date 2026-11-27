produk = input("masukkan nama produk: ")
jumlah_terjual =int(input("masukkan jumlah terjual: "))
total_penjualan = jumlah_terjual*25000
kode = "PRD-2026-0042"

syarat_promosi = jumlah_terjual >= 10 and total_penjualan >= 200000

print(produk.upper())
print(jumlah_terjual)
print(f"total penjualan : rp {total_penjualan:,.2f}")
print("kelayakan promosi: ", syarat_promosi)
print(kode[4:8])
print(kode[9::])
