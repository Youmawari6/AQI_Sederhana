"""Data dan konstanta program."""

INDEKS_BATAS = [50, 100, 200, 300, 500]
BATAS_POLUTAN = {
    "PM2.5": [15.5, 55.4, 150.4, 250.4, 500],
    "PM10":  [50, 150, 350, 420, 500],
    "SO2":   [52, 180, 400, 800, 1200],
    "CO":    [4000, 8000, 15000, 30000, 45000],
    "O3":    [120, 235, 400, 800, 1000],
    "NO2":   [80, 200, 1130, 2260, 3000],
}
# (batas atas, nama, dampak, masker)
KATEGORI = [
    (50,  "BAIK",               "Udara bersih, aman untuk aktivitas luar.",   "Tidak perlu masker."),
    (100, "SEDANG",             "Bisa mengganggu kelompok sangat sensitif.",   "Kelompok sensitif disarankan bermasker."),
    (200, "TIDAK SEHAT",        "Risiko gangguan pernapasan meningkat.",       "WAJIB masker N95/KN95."),
    (300, "SANGAT TIDAK SEHAT", "Risiko serius bagi semua orang.",             "WAJIB masker N95/KN95, terpasang rapat."),
    (999, "BERBAHAYA",          "Darurat, tetap di dalam ruangan.",            "WAJIB N95/KN95, ikuti arahan BPBD."),
]
FAKTOR_TRANSPORT = {"Motor": 0.103, "Mobil bensin": 0.192, "Ojek online": 0.103,
                    "Bus/angkot": 0.089, "KRL/MRT/LRT": 0.041, "Jalan kaki/sepeda": 0.0}
FAKTOR_MAKANAN = {"Daging sapi/kambing": 4.05, "Ayam": 1.04, "Ikan/seafood": 0.77,
                  "Telur (2 butir)": 0.50, "Nabati": 0.30}
FAKTOR_LISTRIK = 0.87
FAKTOR_LPG = 3.0
FAKTOR_SAMPAH = 0.45
RATA_NASIONAL = 6.3          # kg CO2 per orang per hari
SERAPAN_POHON = 21 / 365     # kg CO2 per pohon per hari
# nama kota: [PM2.5, PM10, SO2, CO, O3, NO2]
KOTA = {
    "Jakarta":       [45, 70, 20, 1500, 60, 45],
    "Depok":         [38, 62, 15, 1200, 55, 35],
    "Tangerang":     [42, 68, 18, 1400, 55, 40],
    "Bogor":         [33, 55, 12, 1000, 50, 30],
    "Bekasi":        [48, 75, 22, 1600, 60, 48],
    "Pekanbaru":     [25, 40, 10,  900, 45, 20],
    "Pontianak":     [20, 32,  8,  800, 40, 15],
    "Palangka Raya": [15, 25,  6,  700, 35, 10],
}
FILE_RIWAYAT = "riwayat_aqi.json"
