"""Fungsi bantu input dan tampilan."""
from inti.hitung import cari_kategori, hitung_ispu
from inti.riwayat import simpan_riwayat


def input_angka(teks, minimum=0, maksimum=100000, boleh_kosong=False):
    while True:
        isi = input(f"  {teks} ").strip().replace(",", ".")
        if isi == "" and boleh_kosong:
            return None
        try:
            angka = float(isi)
            if minimum <= angka <= maksimum:
                return angka
        except ValueError:
            pass
        print(f"  Masukkan angka {minimum} - {maksimum}.")


def pilih(teks, opsi):
    for i, o in enumerate(opsi, 1):
        print(f"   [{i}] {o}")
    return int(input_angka(teks, 1, len(opsi))) - 1


def bar(nilai, maks, lebar=20):
    isi = int(min(1, max(0, nilai / maks)) * lebar)
    return "█" * isi + "░" * (lebar - isi)


def tampil_hasil_ispu(label, data):
    ispu, kritis, sub = hitung_ispu(data)
    _, nama, dampak, masker = cari_kategori(ispu)
    print(f"\n  HASIL: {label.upper()}")
    print(f"  {'Polutan':<8}{'Konsentrasi':>12}{'Sub-indeks':>12}")
    for p, si in sub.items():
        tanda = " <- kritis" if p == kritis else ""
        print(f"  {p:<8}{data[p]:>12.1f}{si:>12.0f}  {bar(si, 300, 15)}{tanda}")
    print(f"\n  ISPU {ispu} = {nama}")
    print(f"  Dampak : {dampak}")
    print(f"  Masker : {masker}")
    if ispu > 100:
        print("  !!! WAJIB MEMAKAI MASKER N95/KN95 !!!")
    simpan_riwayat("ISPU", label, ispu, nama)
