"""Fitur 1: Cek kualitas udara kota."""
from inti.data import KOTA
from inti.hitung import data_kota
from inti.tampilan import pilih, tampil_hasil_ispu

JUDUL = "Cek kualitas udara kota"


def jalankan():
    print("\n== 1. CEK KUALITAS UDARA KOTA (data simulasi) ==")
    daftar = list(KOTA)
    kota = daftar[pilih("Pilih kota:", daftar)]
    tampil_hasil_ispu(kota, data_kota(kota))
