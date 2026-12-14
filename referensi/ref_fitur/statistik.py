"""Fitur 6: Riwayat & statistik."""
import os

from inti.data import FILE_RIWAYAT
from inti.riwayat import muat_riwayat

JUDUL = "Riwayat & statistik"


def jalankan():
    print("\n== 6. RIWAYAT & STATISTIK ==")
    data = muat_riwayat()
    if not data:
        print("  Belum ada riwayat.")
        return
    for e in data[-10:]:
        print(f"  {e['waktu']}  {e['jenis']:<7}{e['label']:<18}{e['nilai']:>8}  {e['kategori']}")
    ispu = [e["nilai"] for e in data if e["jenis"] == "ISPU"]
    karbon = [e["nilai"] for e in data if e["jenis"] == "KARBON"]
    if ispu:
        print(f"\n  ISPU   : rata-rata {sum(ispu) / len(ispu):.0f}, terendah {min(ispu)}, "
              f"tertinggi {max(ispu)}, wajib masker {sum(n > 100 for n in ispu)}x")
    if karbon:
        print(f"  Karbon : rata-rata {sum(karbon) / len(karbon):.2f} kg, "
              f"terendah {min(karbon):.2f}, tertinggi {max(karbon):.2f}")
    if input("\n  Hapus riwayat? (y/N): ").strip().lower() == "y" and os.path.exists(FILE_RIWAYAT):
        os.remove(FILE_RIWAYAT)
        print("  Riwayat dihapus.")
