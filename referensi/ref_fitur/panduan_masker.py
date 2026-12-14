"""Fitur 3: Panduan kesehatan & masker."""
from inti.hitung import cari_kategori
from inti.tampilan import input_angka

JUDUL = "Panduan kesehatan & masker"


def jalankan():
    print("\n== 3. PANDUAN KESEHATAN & MASKER ==")
    ispu = input_angka("Nilai ISPU (0-500):", 0, 500)
    _, nama, dampak, masker = cari_kategori(ispu)
    print(f"\n  ISPU {int(ispu)} = {nama}\n  Dampak : {dampak}\n  Masker : {masker}")
    print("\n  Tabel: 0-50 Baik | 51-100 Sedang | 101-200 Tidak Sehat |"
          " 201-300 Sangat Tidak Sehat | 301+ Berbahaya")
