# data dan parameter indeks
INDEKS_BATAS = [50, 100, 200, 300, 500]
BATAS_POLUTAN = {
    "PM2.5": [15.5, 55.4, 150.4, 250.4, 500],
    "PM10":  [50, 150, 350, 420, 500],
    "SO2":   [52, 180, 400, 800, 1200],
    "CO":    [4000, 8000, 15000, 30000, 45000],
    "O3":    [120, 235, 400, 800, 1000],
    "NO2":   [80, 200, 1130, 2260, 3000],
}

# indeks batas atas-bawah, keterangan, dampak, perlu masker tidak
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
RATA_NASIONAL = 6.3       
SERAPAN_POHON = 21 / 365     

#indeks data sesuai peraturan mentri KLH dan BPLH 2026
KOTA = {
    "Jakarta":       [32.3,  55.0, 25.0, 1400, 40.0, 45.0],  
    "Depok":         [37.4,  45.7, 52.3, 1367, 33.6, 51.9], 
    "Tangerang":     [62.0,  73.0, 30.0, 1500, 42.0, 48.0], 
    "Bogor":         [19.0,  36.0, 15.0, 1000, 30.0, 28.0], 
    "Bekasi":        [45.0,  68.0, 35.0, 1600, 45.0, 50.0], 
    "Pekanbaru":     [100.8, 145.0, 20.0, 2200, 38.0, 25.0],
    "Pontianak":     [374.5, 420.0, 25.0, 4500, 40.0, 30.0], 
    "Palangka Raya": [316.8, 395.0, 28.0, 6800, 42.0, 35.0], 
}
FILE_RIWAYAT = "riwayat_aqi.json"
