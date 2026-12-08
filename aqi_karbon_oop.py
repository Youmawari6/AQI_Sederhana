"""
Sistem Analisis Kualitas Udara (ISPU) & Jejak Karbon Harian
Versi sederhana berbasis OOP dengan enkapsulasi.

Konsep OOP yang dipakai:
- Class & objek      : Kota, KategoriISPU, HasilISPU, HasilKarbon, Riwayat, Aplikasi
- Enkapsulasi        : atribut privat (__nama) hanya bisa dibaca lewat @property
- Abstraksi          : class Kalkulator (abstrak) mewajibkan method hitung()
- Pewarisan          : KalkulatorISPU dan KalkulatorKarbon mewarisi Kalkulator
- Polimorfisme       : keduanya punya method hitung() dengan isi berbeda
"""
import json
import os
import random
from abc import ABC, abstractmethod
from datetime import date, datetime


# ==========================================================================
# 1. KOTA
# ==========================================================================
class Kota:
    def __init__(self, nama, provinsi, dasar):
        self.__nama = nama            # privat
        self.__provinsi = provinsi    # privat
        self.__dasar = dict(dasar)    # privat (salinan, agar tidak bisa diubah dari luar)

    @property
    def nama(self):
        return self.__nama

    @property
    def provinsi(self):
        return self.__provinsi

    def ambil_data(self):
        """Data simulasi: C = C_dasar x r, r acak 0,85-1,15 (sama sepanjang hari)."""
        acak = random.Random(f"{self.__nama}-{date.today().isoformat()}")
        return {p: round(v * acak.uniform(0.85, 1.15), 1) for p, v in self.__dasar.items()}


# ==========================================================================
# 2. KATEGORI ISPU
# ==========================================================================
class KategoriISPU:
    def __init__(self, batas, nama, dampak, masker, aktivitas):
        self.__batas = batas
        self.__nama = nama
        self.__dampak = dampak
        self.__masker = masker
        self.__aktivitas = aktivitas

    batas = property(lambda self: self.__batas)
    nama = property(lambda self: self.__nama)
    dampak = property(lambda self: self.__dampak)
    masker = property(lambda self: self.__masker)
    aktivitas = property(lambda self: self.__aktivitas)

    @staticmethod
    def cari(ispu):
        for kat in DAFTAR_KATEGORI:
            if ispu <= kat.batas:
                return kat
        return DAFTAR_KATEGORI[-1]


DAFTAR_KATEGORI = [
    KategoriISPU(50, "BAIK", "Udara bersih, tidak berpengaruh pada kesehatan.",
                 "Tidak perlu masker.", "Aktivitas luar ruangan aman."),
    KategoriISPU(100, "SEDANG", "Dapat mempengaruhi kelompok sangat sensitif.",
                 "Kelompok sensitif disarankan memakai masker.", "Batasi aktivitas berat di luar."),
    KategoriISPU(200, "TIDAK SEHAT", "Meningkatkan risiko gangguan pernapasan.",
                 "WAJIB masker N95/KN95 saat keluar.", "Kurangi aktivitas fisik di luar."),
    KategoriISPU(300, "SANGAT TIDAK SEHAT", "Risiko kesehatan serius bagi semua orang.",
                 "WAJIB masker N95/KN95 dan terpasang rapat.", "Hindari aktivitas luar, tutup jendela."),
    KategoriISPU(10**9, "BERBAHAYA", "Kondisi darurat bagi seluruh populasi.",
                 "WAJIB masker N95/KN95, kain/bedah tidak cukup.", "Tetap di dalam ruangan, ikuti arahan BPBD."),
]


# ==========================================================================
# 3. HASIL PERHITUNGAN
# ==========================================================================
class HasilISPU:
    def __init__(self, sub_indeks, ispu, kritis):
        self.__sub_indeks = sub_indeks
        self.__ispu = ispu
        self.__kritis = kritis

    @property
    def sub_indeks(self):
        return dict(self.__sub_indeks)   # salinan, data asli tetap aman

    @property
    def ispu(self):
        return self.__ispu

    @property
    def kritis(self):
        return self.__kritis

    @property
    def kategori(self):
        return KategoriISPU.cari(self.__ispu)

    @property
    def wajib_masker(self):
        return self.__ispu > 100


class HasilKarbon:
    RATA_NASIONAL = 6.3          # kg CO2 per orang per hari
    SERAPAN_POHON = 21 / 365     # kg CO2 per pohon per hari

    def __init__(self, komponen):
        self.__komponen = komponen
        self.__total = sum(komponen.values())

    @property
    def komponen(self):
        return dict(self.__komponen)

    @property
    def total(self):
        return self.__total

    @property
    def rating(self):
        if self.__total <= self.RATA_NASIONAL / 2:
            return "RENDAH"
        if self.__total <= self.RATA_NASIONAL:
            return "SEDANG"
        if self.__total <= self.RATA_NASIONAL * 2:
            return "TINGGI"
        return "SANGAT TINGGI"

    @property
    def selisih(self):
        return self.__total - self.RATA_NASIONAL

    @property
    def proyeksi_tahunan(self):
        return self.__total * 365 / 1000      # ton

    @property
    def pohon_setara(self):
        return self.__total / self.SERAPAN_POHON   # hari

    @property
    def terbesar(self):
        return max(self.__komponen, key=self.__komponen.get)

    def persen(self, nama):
        return self.__komponen[nama] / self.__total * 100 if self.__total else 0


# ==========================================================================
# 4. KALKULATOR (abstraksi + pewarisan)
# ==========================================================================
class Kalkulator(ABC):
    @abstractmethod
    def hitung(self, data):
        pass


class KalkulatorISPU(Kalkulator):
    __INDEKS = [50, 100, 200, 300, 500]
    __BATAS = {
        "PM2.5": [15.5, 55.4, 150.4, 250.4, 500],
        "PM10":  [50, 150, 350, 420, 500],
        "SO2":   [52, 180, 400, 800, 1200],
        "CO":    [4000, 8000, 15000, 30000, 45000],
        "O3":    [120, 235, 400, 800, 1000],
        "NO2":   [80, 200, 1130, 2260, 3000],
    }
    NAMA_POLUTAN = {"PM2.5": "Partikulat halus", "PM10": "Partikulat kasar", "SO2": "Sulfur dioksida",
                    "CO": "Karbon monoksida", "O3": "Ozon permukaan", "NO2": "Nitrogen dioksida"}

    def __sub_indeks(self, polutan, x):
        """Interpolasi linear: I = (Ia-Ib)/(Xa-Xb) * (x-Xb) + Ib"""
        if polutan not in self.__BATAS:
            raise KeyError(f"Polutan tidak dikenal: {polutan}")
        if x < 0:
            raise ValueError("Konsentrasi tidak boleh negatif")
        xb, ib = 0, 0
        for xa, ia in zip(self.__BATAS[polutan], self.__INDEKS):
            if x <= xa:
                return (ia - ib) / (xa - xb) * (x - xb) + ib
            xb, ib = xa, ia
        return 500

    def hitung(self, data):
        sub = {p: self.__sub_indeks(p, x) for p, x in data.items() if x is not None}
        if not sub:
            raise ValueError("Minimal satu data polutan diperlukan")
        kritis = max(sub, key=sub.get)
        return HasilISPU(sub, int(sub[kritis] + 0.5), kritis)


class KalkulatorKarbon(Kalkulator):
    FAKTOR_TRANSPORT = {"Motor": 0.103, "Mobil bensin": 0.192, "Ojek/taksi online (motor)": 0.103,
                        "Bus/angkot": 0.089, "KRL/MRT/LRT": 0.041, "Jalan kaki/sepeda": 0.0}
    FAKTOR_MAKANAN = {"Daging sapi/kambing": 4.05, "Ayam": 1.04, "Ikan/seafood": 0.77,
                      "Telur (2 butir)": 0.50, "Nabati (tahu/tempe/sayur)": 0.30}
    __LISTRIK = 0.87
    __LPG = 3.0
    __SAMPAH = 0.45

    def hitung(self, data):
        n = max(1, int(data.get("penghuni", 1)))
        komponen = {
            "Transportasi":  sum(self.FAKTOR_TRANSPORT[m] * km for m, km in data.get("transport", [])),
            "Listrik":       data.get("kwh_bulan", 0) / 30 / n * self.__LISTRIK,
            "Memasak (LPG)": data.get("lpg_kg_bulan", 0) / 30 / n * self.__LPG,
            "Makanan":       sum(self.FAKTOR_MAKANAN[j] * p for j, p in data.get("makanan", {}).items()),
            "Sampah":        data.get("sampah_kg", 0) * self.__SAMPAH,
        }
        return HasilKarbon(komponen)


# ==========================================================================
# 5. RIWAYAT (file JSON)
# ==========================================================================
class Riwayat:
    def __init__(self, path):
        self.__path = path

    def muat(self):
        try:
            with open(self.__path, encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, list) else []
        except (OSError, json.JSONDecodeError):
            return []

    def simpan(self, jenis, label, nilai, kategori):
        data = self.muat()
        data.append({"jenis": jenis, "label": label, "nilai": nilai, "kategori": kategori,
                     "waktu": datetime.now().strftime("%Y-%m-%d %H:%M")})
        try:
            with open(self.__path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except OSError:
            print("  (Riwayat gagal disimpan.)")
            return False

    def hapus(self):
        if os.path.exists(self.__path):
            os.remove(self.__path)


# ==========================================================================
# 6. BANTU INPUT & TAMPILAN
# ==========================================================================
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


# ==========================================================================
# 7. APLIKASI (menu + 7 fitur)
# ==========================================================================
class Aplikasi:
    def __init__(self):
        self.__ispu = KalkulatorISPU()
        self.__karbon = KalkulatorKarbon()
        self.__riwayat = Riwayat("riwayat_aqi.json")
        self.__karbon_terakhir = None
        self.__kota = [
            Kota("Jakarta", "DKI Jakarta", {"PM2.5": 45, "PM10": 70, "O3": 60, "CO": 1500, "NO2": 45, "SO2": 20}),
            Kota("Depok", "Jawa Barat", {"PM2.5": 38, "PM10": 62, "O3": 55, "CO": 1200, "NO2": 35, "SO2": 15}),
            Kota("Tangerang", "Banten", {"PM2.5": 42, "PM10": 68, "O3": 55, "CO": 1400, "NO2": 40, "SO2": 18}),
            Kota("Bogor", "Jawa Barat", {"PM2.5": 33, "PM10": 55, "O3": 50, "CO": 1000, "NO2": 30, "SO2": 12}),
            Kota("Bekasi", "Jawa Barat", {"PM2.5": 48, "PM10": 75, "O3": 60, "CO": 1600, "NO2": 48, "SO2": 22}),
            Kota("Pekanbaru", "Riau", {"PM2.5": 25, "PM10": 40, "O3": 45, "CO": 900, "NO2": 20, "SO2": 10}),
            Kota("Pontianak", "Kalimantan Barat", {"PM2.5": 20, "PM10": 32, "O3": 40, "CO": 800, "NO2": 15, "SO2": 8}),
            Kota("Palangka Raya", "Kalimantan Tengah", {"PM2.5": 15, "PM10": 25, "O3": 35, "CO": 700, "NO2": 10, "SO2": 6}),
        ]

    # -- tampilan hasil ISPU (dipakai fitur 1 & 2) --
    def __tampil_ispu(self, label, data):
        hasil = self.__ispu.hitung(data)
        kat = hasil.kategori
        print(f"\n  HASIL: {label.upper()}")
        print(f"  {'Polutan':<8}{'Konsentrasi':>12}{'Sub-indeks':>12}")
        for p, si in hasil.sub_indeks.items():
            tanda = " <- kritis" if p == hasil.kritis else ""
            print(f"  {p:<8}{data[p]:>12.1f}{si:>12.0f}  {bar(si, 300, 15)}{tanda}")
        print(f"\n  ISPU {hasil.ispu} = {kat.nama}")
        print(f"  Parameter kritis : {hasil.kritis} ({KalkulatorISPU.NAMA_POLUTAN[hasil.kritis]})")
        print(f"  Dampak           : {kat.dampak}")
        print(f"  Aktivitas        : {kat.aktivitas}")
        print(f"  Masker           : {kat.masker}")
        if hasil.wajib_masker:
            print("  !!! WAJIB MEMAKAI MASKER N95/KN95 !!!")
        self.__riwayat.simpan("ISPU", label, hasil.ispu, kat.nama)

    # -- Fitur 1 --
    def cek_kota(self):
        print("\n== 1. CEK KUALITAS UDARA KOTA (data simulasi) ==")
        kota = self.__kota[pilih("Pilih kota:", [f"{k.nama} ({k.provinsi})" for k in self.__kota])]
        self.__tampil_ispu(kota.nama, kota.ambil_data())

    # -- Fitur 2 --
    def hitung_manual(self):
        print("\n== 2. HITUNG ISPU DARI DATA SENDIRI ==")
        print("  Isi konsentrasi (ug/m3), tekan Enter jika tidak ada data.")
        while True:
            data = {p: input_angka(f"{p:<6}({nama}):", boleh_kosong=True)
                    for p, nama in KalkulatorISPU.NAMA_POLUTAN.items()}
            if data["PM2.5"] is not None or data["PM10"] is not None:
                break
            print("  PM2.5 atau PM10 wajib diisi.")
        label = input("  Nama lokasi: ").strip() or "Lokasi sendiri"
        self.__tampil_ispu(label, data)

    # -- Fitur 3 --
    def panduan_masker(self):
        print("\n== 3. PANDUAN KESEHATAN & MASKER ==")
        ispu = input_angka("Nilai ISPU (0-500):", 0, 500)
        kat = KategoriISPU.cari(ispu)
        print(f"\n  ISPU {int(ispu)} = {kat.nama}")
        print(f"  Dampak    : {kat.dampak}\n  Masker    : {kat.masker}\n  Aktivitas : {kat.aktivitas}")
        print("\n  Tabel: 0-50 Baik | 51-100 Sedang | 101-200 Tidak Sehat |"
              " 201-300 Sangat Tidak Sehat | 301+ Berbahaya")
        print("\n  Catatan penting:")
        print("  - Asap karhutla memperkaya PM2.5: masker kain/bedah TIDAK cukup.")
        print("  - Gunakan N95/KN95/KF94 yang menempel rapat di wajah.")
        print("  - Kelompok sensitif: anak, lansia, ibu hamil, penderita asma/jantung.")

    # -- Fitur 4 --
    def jejak_karbon(self):
        print("\n== 4. KALKULATOR JEJAK KARBON HARIAN ==")
        moda = list(KalkulatorKarbon.FAKTOR_TRANSPORT)
        data = {"transport": [], "makanan": {}}
        while True:
            i = pilih("Pilih moda transportasi:", moda + ["Selesai"])
            if i == len(moda):
                break
            data["transport"].append((moda[i], input_angka(f"Jarak {moda[i]} (km):", 0, 2000)))
        data["penghuni"] = int(input_angka("Jumlah penghuni rumah:", 1, 50))
        data["kwh_bulan"] = input_angka("Listrik per bulan (kWh):")
        data["lpg_kg_bulan"] = input_angka("LPG per bulan (kg):", 0, 1000)
        print("  Jumlah porsi makanan hari ini:")
        data["makanan"] = {j: input_angka(f"{j}:", 0, 30) for j in KalkulatorKarbon.FAKTOR_MAKANAN}
        data["sampah_kg"] = input_angka("Sampah hari ini (kg):", 0, 100)

        hasil = self.__karbon.hitung(data)
        self.__karbon_terakhir = hasil

        print("\n  RINCIAN EMISI (kg CO2e)")
        for nama, nilai in hasil.komponen.items():
            print(f"  {nama:<15}{nilai:>7.2f}  {hasil.persen(nama):>5.1f}%  {bar(hasil.persen(nama), 100)}")
        print(f"\n  TOTAL {hasil.total:.2f} kg CO2e = {hasil.rating}")
        arah = "di atas" if hasil.selisih > 0 else "di bawah"
        print(f"  Rata-rata nasional {HasilKarbon.RATA_NASIONAL} kg (kamu {abs(hasil.selisih):.2f} kg {arah})")
        print(f"  Proyeksi setahun : {hasil.proyeksi_tahunan:.2f} ton CO2e")
        print(f"  Setara serapan   : 1 pohon selama {hasil.pohon_setara:.0f} hari")
        self.__riwayat.simpan("KARBON", "Harian", round(hasil.total, 2), hasil.rating)

    # -- Fitur 5 --
    def ranking(self):
        print("\n== 5. RANKING KUALITAS UDARA ANTAR KOTA ==")
        baris = sorted(((k, self.__ispu.hitung(k.ambil_data())) for k in self.__kota),
                       key=lambda x: x[1].ispu)
        for no, (k, h) in enumerate(baris, 1):
            print(f"  {no}. {k.nama:<14}{h.ispu:>4}  {h.kategori.nama:<20}{bar(h.ispu, 300)}")
        k, h = baris[-1]
        print(f"\n  Udara terburuk: {k.nama} (ISPU {h.ispu})")
        if h.wajib_masker:
            print("  Warga kota tersebut WAJIB memakai masker N95/KN95.")

    # -- Fitur 6 --
    def riwayat(self):
        print("\n== 6. RIWAYAT & STATISTIK ==")
        data = self.__riwayat.muat()
        if not data:
            print("  Belum ada riwayat. Jalankan fitur 1, 2, atau 4 dulu.")
            return
        for e in data[-10:]:
            print(f"  {e['waktu']}  {e['jenis']:<7}{e['label'][:16]:<18}{e['nilai']:>8}  {e['kategori']}")
        ispu = [e["nilai"] for e in data if e["jenis"] == "ISPU"]
        karbon = [e["nilai"] for e in data if e["jenis"] == "KARBON"]
        if ispu:
            print(f"\n  ISPU   : {len(ispu)} data | rata-rata {sum(ispu) / len(ispu):.0f} | terendah {min(ispu)}"
                  f" | tertinggi {max(ispu)} | wajib masker {sum(n > 100 for n in ispu)}x")
        if karbon:
            print(f"  Karbon : {len(karbon)} data | rata-rata {sum(karbon) / len(karbon):.2f} kg"
                  f" | terendah {min(karbon):.2f} | tertinggi {max(karbon):.2f}")
        if input("\n  Hapus riwayat? (y/N): ").strip().lower() == "y":
            self.__riwayat.hapus()
            print("  Riwayat dihapus.")

    # -- Fitur 7 --
    def tips(self):
        print("\n== 7. TIPS KURANGI KARBON & CEGAH KARHUTLA ==")
        saran = {
            "Transportasi":  "Beralih ke KRL/bus, berbagi tumpangan, atau jalan kaki jarak dekat.",
            "Listrik":       "Matikan perangkat standby, pakai lampu LED, atur AC di 24-26 C.",
            "Memasak (LPG)": "Gunakan panci bertutup/presto dan matikan api lebih awal.",
            "Makanan":       "Kurangi daging sapi, ganti sebagian dengan ayam, ikan, atau nabati.",
            "Sampah":        "Pilah sampah, kompos sisa makanan, kurangi plastik sekali pakai.",
        }
        if self.__karbon_terakhir and self.__karbon_terakhir.total > 0:
            terbesar = self.__karbon_terakhir.terbesar
            print(f"  Penyumbang terbesar hitungan terakhir: {terbesar}")
            print(f"  >> {saran[terbesar]}\n")
        for t in ("Pilih transportasi umum atau kendaraan listrik.",
                  "Hemat listrik dan pilih perangkat berlabel hemat energi.",
                  "Kurangi sampah makanan dan sampah plastik.",
                  "Jangan membakar lahan atau sampah sembarangan."):
            print(f"  * {t}")

    # -- Menu utama --
    def jalankan(self):
        menu = {
            1: ("Cek kualitas udara kota", self.cek_kota),
            2: ("Hitung ISPU dari data sendiri", self.hitung_manual),
            3: ("Panduan kesehatan & masker", self.panduan_masker),
            4: ("Kalkulator jejak karbon harian", self.jejak_karbon),
            5: ("Ranking kualitas udara antar kota", self.ranking),
            6: ("Riwayat & statistik", self.riwayat),
            7: ("Tips kurangi karbon & cegah karhutla", self.tips),
        }
        while True:
            print("\n" + "=" * 50)
            print("  SISTEM ANALISIS KUALITAS UDARA & JEJAK KARBON")
            print("=" * 50)
            for no, (judul, _) in menu.items():
                print(f"   [{no}] {judul}")
            print("   [0] Keluar")
            try:
                pilihan = int(input_angka("Pilih menu [0-7]:", 0, 7))
                if pilihan == 0:
                    break
                menu[pilihan][1]()
                input("\n  Tekan Enter untuk kembali ke menu...")
            except (KeyboardInterrupt, EOFError):
                break
            except Exception as err:          # error lain tidak menghentikan program
                print(f"  Terjadi kesalahan: {err}")
        print("\n  Terima kasih. Tetap sehat dan jaga udara kita!")


if __name__ == "__main__":
    Aplikasi().jalankan()
