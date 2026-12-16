
"""Fitur 4: Kalkulator jejak karbon harian."""

from inti.data import FAKTOR_MAKANAN, FAKTOR_TRANSPORT, RATA_NASIONAL, SERAPAN_POHON
from inti.hitung import hitung_karbon, rating_karbon
from inti.riwayat import simpan_riwayat
from inti.tampilan import bar, input_angka, pilih

JUDUL = "Kalkulator jejak karbon harian"

def jalankan():
    print("\n== 4. KALKULATOR JEJAK KARBON HARIAN ==")

    # Transportasi
    print("\nMasukkan transportasi yang kamu gunakan hari ini.")
    print("Jarak dihitung dari total perjalanan (pergi-pulang).")

    moda = list(FAKTOR_TRANSPORT)
    transport = []

    while True:
        i = pilih("Pilih transportasi:", moda + ["Selesai"])
        if i == len(moda):
            break
        transport.append((moda[i], input_angka(f"Jarak {moda[i]} (km):", 0, 2000)))

    # Data rumah
    penghuni = int(input_angka("\nJumlah orang di rumah: ", 1, 50))
    kwh = input_angka("Pemakaian listrik sebulan (kWh): ")
    lpg = input_angka("Pemakaian LPG sebulan (kg): ", 0, 1000)

    # Makanan
    print("\nJumlah porsi makanan hari ini (tidak makan = 0):")
    makanan = {j: input_angka(f"{j}: ", 0, 30) for j in FAKTOR_MAKANAN}

    # Sampah
    sampah = input_angka("\nSampah hari ini (kg): ", 0, 100)

    # Perhitungan
    print("\nMenghitung jejak karbon...")

    komponen, total = hitung_karbon(transport, penghuni, kwh, lpg, makanan, sampah)
    rating = rating_karbon(total)

    print("\n== HASIL JEJAK KARBON ==")
    for nama, nilai in komponen.items():
        persen = nilai / total * 100 if total else 0
        print(f"{nama:<13} {nilai:>6.2f} kg ({persen:>5.1f}%) {bar(persen, 100)}")

    print(f"\nTotal emisi : {total:.2f} kg CO2e")
    print(f"Kategori    : {rating}")

    selisih = total - RATA_NASIONAL
    if selisih > 0:
        posisi = "di atas"
    elif selisih < 0:
        posisi = "di bawah"
    else:
        posisi = "sama dengan"

    print(f"Rata-rata nasional: {RATA_NASIONAL} kg ({abs(selisih):.2f} kg {posisi})")
    print(f"Proyeksi setahun  : {total * 365 / 1000:.2f} ton CO2e")
    print(f"Setara serapan    : 1 pohon selama {total / SERAPAN_POHON:.0f} hari")

    if total > 0:
        print(f"Emisi terbesar    : {max(komponen, key=komponen.get)}")

    simpan_riwayat("KARBON", "Harian", round(total, 2), rating)
