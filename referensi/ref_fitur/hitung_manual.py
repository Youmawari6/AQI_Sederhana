"""Fitur 2: Hitung ISPU dari data sendiri."""
from inti.data import BATAS_POLUTAN
from inti.tampilan import input_angka, tampil_hasil_ispu

JUDUL = "Hitung ISPU dari data sendiri"


def jalankan():
    print("\n== 2. HITUNG ISPU DARI DATA SENDIRI ==")
    print("  Isi konsentrasi (ug/m3), tekan Enter jika tidak ada data.")
    while True:
        data = {p: input_angka(f"{p}:", boleh_kosong=True) for p in BATAS_POLUTAN}
        if data["PM2.5"] is not None or data["PM10"] is not None:
            break
        print("  PM2.5 atau PM10 wajib diisi.")
    label = input("  Nama lokasi: ").strip() or "Lokasi sendiri"
    tampil_hasil_ispu(label, data)
