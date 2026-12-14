"""Fitur 5: Ranking kualitas udara antar kota."""
from inti.data import KOTA
from inti.hitung import cari_kategori, data_kota, hitung_ispu
from inti.tampilan import bar

JUDUL = "Ranking kualitas udara antar kota"


def jalankan():
    print("\n== 5. RANKING KUALITAS UDARA ANTAR KOTA ==")
    hasil = [(kota, hitung_ispu(data_kota(kota))[0]) for kota in KOTA]
    hasil.sort(key=lambda x: x[1])
    for no, (kota, ispu) in enumerate(hasil, 1):
        print(f"  {no}. {kota:<14}{ispu:>4}  {cari_kategori(ispu)[1]:<20}{bar(ispu, 300)}")
    kota, ispu = hasil[-1]
    print(f"\n  Udara terburuk: {kota} (ISPU {ispu})")
    if ispu > 100:
        print("  Warga kota tersebut WAJIB memakai masker N95/KN95.")
