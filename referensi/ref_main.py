"""
Sistem Analisis Kualitas Udara (ISPU) & Jejak Karbon Harian
Jalankan dengan: python main.py
"""
from fitur import cek_kota, hitung_manual, panduan_masker, jejak_karbon, ranking, statistik, tips
from inti.tampilan import input_angka

# Setiap fitur adalah satu file yang punya JUDUL dan fungsi jalankan()
MENU = {
    1: (cek_kota.JUDUL, cek_kota.jalankan),
    2: (hitung_manual.JUDUL, hitung_manual.jalankan),
    3: (panduan_masker.JUDUL, panduan_masker.jalankan),
    4: (jejak_karbon.JUDUL, jejak_karbon.jalankan),
    5: (ranking.JUDUL, ranking.jalankan),
    6: (statistik.JUDUL, statistik.jalankan),
    7: (tips.JUDUL, tips.jalankan),
}


def main():
    while True:
        print("\n" + "=" * 50)
        print("  SISTEM ANALISIS KUALITAS UDARA & JEJAK KARBON")
        print("=" * 50)
        for no, (judul, _) in MENU.items():
            print(f"   [{no}] {judul}")
        print("   [0] Keluar")
        try:
            pilihan = int(input_angka("Pilih menu [0-7]:", 0, 7))
            if pilihan == 0:
                break
            MENU[pilihan][1]()
            input("\n  Tekan Enter untuk kembali ke menu...")
        except (KeyboardInterrupt, EOFError):
            break
    print("\n  Terima kasih. Tetap sehat dan jaga udara kita!")


if __name__ == "__main__":
    main()
