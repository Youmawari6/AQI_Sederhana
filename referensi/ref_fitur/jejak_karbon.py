"""Fitur 4: Kalkulator jejak karbon harian."""
from inti.data import FAKTOR_MAKANAN, FAKTOR_TRANSPORT, RATA_NASIONAL, SERAPAN_POHON
from inti.hitung import hitung_karbon, rating_karbon
from inti.riwayat import simpan_riwayat
from inti.tampilan import bar, input_angka, pilih

JUDUL = "Kalkulator jejak karbon harian"


def jalankan():
    print("\n== 4. KALKULATOR JEJAK KARBON HARIAN ==")
    moda = list(FAKTOR_TRANSPORT)
    transport = []
    while True:
        i = pilih("Pilih moda transportasi:", moda + ["Selesai"])
        if i == len(moda):
            break
        transport.append((moda[i], input_angka(f"Jarak {moda[i]} (km):", 0, 2000)))

    penghuni = int(input_angka("Jumlah penghuni rumah:", 1, 50))
    kwh = input_angka("Listrik per bulan (kWh):")
    lpg = input_angka("LPG per bulan (kg):", 0, 1000)
    print("  Jumlah porsi makanan hari ini:")
    makanan = {j: input_angka(f"{j}:", 0, 30) for j in FAKTOR_MAKANAN}
    sampah = input_angka("Sampah hari ini (kg):", 0, 100)

    komponen, total = hitung_karbon(transport, penghuni, kwh, lpg, makanan, sampah)
    rating = rating_karbon(total)

    print("\n  RINCIAN EMISI (kg CO2e)")
    for nama, nilai in komponen.items():
        persen = nilai / total * 100 if total else 0
        print(f"  {nama:<13}{nilai:>7.2f}  {persen:>5.1f}%  {bar(persen, 100)}")
    print(f"\n  TOTAL {total:.2f} kg CO2e = {rating}")
    selisih = total - RATA_NASIONAL
    print(f"  Rata-rata nasional {RATA_NASIONAL} kg (kamu {abs(selisih):.2f} kg "
          f"{'di atas' if selisih > 0 else 'di bawah'})")
    print(f"  Proyeksi setahun : {total * 365 / 1000:.2f} ton CO2e")
    print(f"  Setara serapan   : 1 pohon selama {total / SERAPAN_POHON:.0f} hari")
    if total > 0:
        print(f"  Penyumbang terbesar: {max(komponen, key=komponen.get)}")
    simpan_riwayat("KARBON", "Harian", round(total, 2), rating)
