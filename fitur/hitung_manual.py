
"""Fitur 2: Hitung ISPU dari data sendiri."""
import time
from inti.data import BATAS_POLUTAN
from inti.tampilan import input_angka, tampil_hasil_ispu

JUDUL = "Hitung ISPU dari data sendiri"


def animasi(teks="Memproses", durasi=1.5):
    simbol = ["|", "/", "-", "\\"]
    akhir = time.time() + durasi

    while time.time() < akhir:
        for s in simbol:
            print(f"\r  {teks} {s}", end="", flush=True)
            time.sleep(0.1)

    print(f"\r  {teks} selesai! ✓")


def jalankan():
    print("\n== 2. HITUNG ISPU DARI DATA SENDIRI ==")

    animasi("Menyiapkan sistem", 1)

    print("  Isi konsentrasi (ug/m3), tekan Enter jika tidak ada data.")

    while True:
        data = {p: input_angka(f"{p}:", boleh_kosong=True) for p in BATAS_POLUTAN}

        if data["PM2.5"] is not None or data["PM10"] is not None:
            break

        print("  PM2.5 atau PM10 wajib diisi.")

    label = input("  Nama lokasi: ").strip() or "Lokasi sendiri"

    print()
    animasi("Menghitung nilai ISPU", 2)

    tampil_hasil_ispu(label, data)
