#Fitur1: Cek kualitas udara kota.
from inti.data import KOTA
from inti.tampilan import pilih, tampil_hasil_ispu
from inti.hitung import data_kota

JUDUL = "Cek kualitas udara kota"


def jalankan():
    print("\n== 1. CEK KUALITAS UDARA KOTA (data simulasi) ==")
    kota = list(KOTA)[pilih("Pilih kota:", list(KOTA))]
    tampil_hasil_ispu(kota, data_kota(kota))

