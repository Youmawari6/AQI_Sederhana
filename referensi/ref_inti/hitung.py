"""Semua rumus perhitungan."""
import random
from datetime import date

from inti.data import (BATAS_POLUTAN, FAKTOR_LISTRIK, FAKTOR_LPG, FAKTOR_MAKANAN, FAKTOR_SAMPAH,
                       FAKTOR_TRANSPORT, INDEKS_BATAS, KATEGORI, KOTA, RATA_NASIONAL)


def sub_indeks(polutan, x):
    """Interpolasi linear: I = (Ia-Ib)/(Xa-Xb) * (x-Xb) + Ib"""
    xb, ib = 0, 0
    for xa, ia in zip(BATAS_POLUTAN[polutan], INDEKS_BATAS):
        if x <= xa:
            return (ia - ib) / (xa - xb) * (x - xb) + ib
        xb, ib = xa, ia
    return 500


def hitung_ispu(data):
    """ISPU = sub-indeks tertinggi. Mengembalikan (ispu, polutan_kritis, semua_sub)."""
    sub = {p: sub_indeks(p, x) for p, x in data.items() if x is not None}
    kritis = max(sub, key=sub.get)
    return int(sub[kritis] + 0.5), kritis, sub


def cari_kategori(ispu):
    for kat in KATEGORI:
        if ispu <= kat[0]:
            return kat
    return KATEGORI[-1]


def hitung_karbon(transport, penghuni, kwh, lpg, makanan, sampah):
    komponen = {
        "Transportasi": sum(FAKTOR_TRANSPORT[m] * km for m, km in transport),
        "Listrik":      kwh / 30 / penghuni * FAKTOR_LISTRIK,
        "LPG":          lpg / 30 / penghuni * FAKTOR_LPG,
        "Makanan":      sum(FAKTOR_MAKANAN[j] * n for j, n in makanan.items()),
        "Sampah":       sampah * FAKTOR_SAMPAH,
    }
    return komponen, sum(komponen.values())


def rating_karbon(total):
    if total <= RATA_NASIONAL / 2:
        return "RENDAH"
    if total <= RATA_NASIONAL:
        return "SEDANG"
    if total <= RATA_NASIONAL * 2:
        return "TINGGI"
    return "SANGAT TINGGI"


def data_kota(nama):
    """Data simulasi: nilai dasar x faktor acak 0,85-1,15 (sama sepanjang hari)."""
    acak = random.Random(nama + str(date.today()))
    nilai = [round(v * acak.uniform(0.85, 1.15), 1) for v in KOTA[nama]]
    return dict(zip(BATAS_POLUTAN, nilai))
