"""Penyimpanan riwayat ke file JSON."""
import json
from datetime import datetime

from inti.data import FILE_RIWAYAT


def muat_riwayat():
    try:
        with open(FILE_RIWAYAT, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def simpan_riwayat(jenis, label, nilai, kategori):
    data = muat_riwayat()
    data.append({"jenis": jenis, "label": label, "nilai": nilai, "kategori": kategori,
                 "waktu": datetime.now().strftime("%Y-%m-%d %H:%M")})
    with open(FILE_RIWAYAT, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
