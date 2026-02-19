while True:
    try:
        hari = int(input("Berapa hari kamu terlambat mengembalikan buku?: ").strip())
    except ValueError:
        print("Input tidak valid. Masukkan angka bulat.")
        continue
    if hari < 0:
        print("Input tidak valid: hari tidak boleh negatif. Silakan coba lagi.")
        continue
    break

if hari == 0:
    print("Tidak ada keterlambatan. Terima kasih.")
    raise SystemExit

premium = input("Apakah kamu anggota premium? (ya/tidak): ")
edukasi = input("Apakah kamu meminjam buku edukasi? (ya/tidak): ")

denda = 0

if hari == 1:
    denda = 5000
elif hari <= 5:
    denda = 5000 + (hari - 1) * 3000
else:
    denda = 5000 + 4 * 3000 + (hari - 5) * 5000
if premium == "ya":
    denda *= 0.75
if edukasi == "ya":
    denda *= 0.9

print(f"Denda yang harus dibayar: Rp{denda:.2f}")