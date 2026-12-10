# Sistem Analisis Kualitas Udara (ISPU) & Jejak Karbon Harian

Program Python berbasis terminal untuk memantau kualitas udara kota-kota di Indonesia dan menghitung jejak karbon harian. Ditulis dengan fungsi dan dipecah menjadi modul per fitur untuk dikerjakan bersama oleh 7 anggota kelompok.

> Aturan utama program: **jika ISPU > 100 (Tidak Sehat atau lebih buruk), pengguna WAJIB memakai masker N95/KN95.**

## Fitur

| No | Fitur | File |
|----|-------|------|
| 1 | Cek kualitas udara kota (8 kota, data simulasi) | `fitur/cek_kota.py` |
| 2 | Hitung ISPU dari data sendiri | `fitur/hitung_manual.py` |
| 3 | Panduan kesehatan & masker | `fitur/panduan_masker.py` |
| 4 | Kalkulator jejak karbon harian | `fitur/jejak_karbon.py` |
| 5 | Ranking kualitas udara antar kota | `fitur/ranking.py` |
| 6 | Riwayat & statistik | `fitur/statistik.py` |
| 7 | Tips kurangi karbon & cegah karhutla | `fitur/tips.py` |

Pembagian tugas dan cara kerja di GitHub ada di [PANDUAN_KELOMPOK.md](PANDUAN_KELOMPOK.md).

## Cara Menjalankan

Persyaratan: **Python 3.8 atau lebih baru**, tanpa library tambahan.

```
python main.py
```

Selalu jalankan `main.py`, bukan file di dalam folder `fitur/` atau `inti/`.

## Struktur Folder

```
├── main.py                  menu utama
├── inti/                    bagian yang dipakai bersama
│   ├── data.py              konstanta dan data 8 kota
│   ├── hitung.py            semua rumus perhitungan
│   ├── riwayat.py           baca/tulis riwayat (JSON)
│   └── tampilan.py          input_angka, pilih, bar, tampil_hasil_ispu
├── fitur/                   satu file per fitur, masing-masing punya JUDUL dan jalankan()
├── README.md
├── PANDUAN_KELOMPOK.md
└── .gitignore
```

File `riwayat_aqi.json` dibuat otomatis di folder program saat hasil pertama disimpan.

## Desain Program

Program ini memakai **fungsi dan modul**, tanpa class. Alasannya, program berukuran kecil, data mengalir satu arah (input → hitung → tampil → simpan), dan tidak ada objek yang perlu menyimpan keadaan dalam waktu lama. Pemisahan per file sudah cukup untuk membagi kerja 7 anggota.

- **Data terpisah dari rumus:** angka-angka acuan hanya ada di `inti/data.py`, sehingga mengubah faktor emisi tidak perlu menyentuh rumus.
- **Rumus terpusat:** semua perhitungan ada di `inti/hitung.py` dan bisa diuji tanpa menjalankan menu.
- **Bentuk fitur seragam:** setiap file fitur punya `JUDUL` dan `jalankan()`, sehingga menu cukup memanggil `MENU[pilihan - 1].jalankan()`.

## Rumus Perhitungan

### ISPU (Permen LHK No. P.14/MENLHK/SETJEN/KUM.1/7/2020)

$$I = \frac{I_a - I_b}{X_a - X_b}\,(X_x - X_b) + I_b$$

$X_x$ konsentrasi terukur; $X_a$, $X_b$ batas atas dan bawah konsentrasi; $I_a$, $I_b$ batas atas dan bawah indeks. Konsentrasi di atas batas tertinggi diberi sub-indeks 500. **ISPU akhir = sub-indeks tertinggi** (dibulatkan); polutannya disebut parameter kritis.

| Polutan | Indeks 50 | 100 | 200 | 300 | 500 |
|---------|-----------|-----|-----|-----|-----|
| PM2.5 | 15,5 | 55,4 | 150,4 | 250,4 | 500 |
| PM10 | 50 | 150 | 350 | 420 | 500 |
| SO2 | 52 | 180 | 400 | 800 | 1200 |
| CO | 4000 | 8000 | 15000 | 30000 | 45000 |
| O3 | 120 | 235 | 400 | 800 | 1000 |
| NO2 | 80 | 200 | 1130 | 2260 | 3000 |

Kategori: 0-50 Baik, 51-100 Sedang, 101-200 Tidak Sehat, 201-300 Sangat Tidak Sehat, 301+ Berbahaya.

### Jejak Karbon (kg CO2e per orang per hari)

| Komponen | Rumus | Faktor emisi |
|----------|-------|--------------|
| Transportasi | Σ (faktor × km) | Motor/ojek 0,103; mobil 0,192; bus/angkot 0,089; KRL/MRT/LRT 0,041 |
| Listrik | kWh/bulan ÷ 30 ÷ penghuni × 0,87 | 0,87 kg/kWh |
| LPG | kg/bulan ÷ 30 ÷ penghuni × 3,0 | 3,0 kg/kg |
| Makanan | Σ (faktor × porsi) | Sapi/kambing 4,05; ayam 1,04; ikan 0,77; telur 0,50; nabati 0,30 |
| Sampah | kg × 0,45 | 0,45 kg/kg |

Rating dibandingkan dengan rata-rata nasional 6,3 kg/hari: Rendah (≤ 3,15), Sedang (≤ 6,3), Tinggi (≤ 12,6), Sangat Tinggi (> 12,6). Proyeksi setahun = total × 365 ÷ 1000 ton; setara pohon = total ÷ (21 ÷ 365) hari.

## Catatan

- Data kota di Fitur 1 dan 5 adalah simulasi (nilai dasar × faktor acak 0,85-1,15, tetap sama dalam satu hari). Untuk kondisi nyata, gunakan Fitur 2 dengan data stasiun pemantau resmi.
- Faktor emisi bersifat perkiraan rata-rata.
- Program ini alat edukasi, bukan pengganti saran tenaga medis atau arahan resmi BPBD.

## Referensi

- Permen LHK No. P.14/MENLHK/SETJEN/KUM.1/7/2020 tentang Indeks Standar Pencemar Udara
- DEFRA/IPCC (faktor emisi transportasi dan makanan), perkiraan faktor emisi grid listrik Indonesia
