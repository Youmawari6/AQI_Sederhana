"""Fitur 5: Ranking kualitas udara antar kota."""
from inti.data import KOTA
from inti.hitung import cari_kategori, data_kota, hitung_ispu
from inti.tampilan import bar

JUDUL = "Ranking kualitas udara antar kota"


def jalankan():
    print("\n== 5. RANKING KUALITAS UDARA ANTAR KOTA ==")

    # 1. Hitung ISPU setiap kota
    hasil = []
    for kota in KOTA:
        data = data_kota(kota)
        ispu = hitung_ispu(data)[0]
        hasil.append([ispu, kota])  
        
    # 2. Urutkan dari ISPU terendah
    hasil.sort()

    # 3. Tampilkan daftar ranking
    nomor = 1
    for item in hasil:
        ispu = item[0]
        kota = item[1]
        kategori = cari_kategori(ispu)[1]
        print(f"  {nomor}. {kota:<14}{ispu:>4}  {kategori:<20}{bar(ispu, 300)}")
        nomor = nomor + 1

    # 4. Tampilkan kota terburuk (urutan paling akhir)
    ispu_terburuk = hasil[-1][0]
    kota_terburuk = hasil[-1][1]
    print(f"\n  Udara terburuk: {kota_terburuk} (ISPU {ispu_terburuk})")

    # 5. Cek apakah ISPU > 100
    if ispu_terburuk > 100:
        print("  Warga kota tersebut WAJIB memakai masker N95/KN95.")
