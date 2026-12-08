# Sistem Analisis Kualitas Udara (ISPU) & Jejak Karbon Harian

Program Python berbasis terminal untuk memantau kualitas udara kota-kota di Indonesia dan menghitung jejak karbon harian. Program ditulis dengan pendekatan **OOP (Object-Oriented Programming)** dan **enkapsulasi**.

## Latar Belakang

Kualitas udara yang buruk sangat memengaruhi kesehatan, terutama di kota besar dan daerah rawan kebakaran hutan dan lahan (karhutla). Program ini membantu pengguna memahami:

1. Kualitas udara (ISPU) dan **kapan wajib memakai masker**, berdasarkan Permen LHK No. P.14/MENLHK/SETJEN/KUM.1/7/2020.
2. Kontribusi aktivitas harian terhadap emisi karbon, untuk membangun kesadaran mengurangi jejak karbon.

> Aturan utama program: **jika ISPU > 100 (Tidak Sehat atau lebih buruk), pengguna WAJIB memakai masker N95/KN95.**

## Fitur

| No | Fitur | Keterangan |
|----|-------|------------|
| 1 | Cek kualitas udara kota | Pilih kota, program menghitung ISPU dari 6 polutan (PM2.5, PM10, SO2, CO, O3, NO2) |
| 2 | Hitung ISPU dari data sendiri | Input konsentrasi polutan hasil pengukuran, sub-indeks dihitung otomatis |
| 3 | Panduan kesehatan & masker | Kategori, dampak, rekomendasi masker, dan aktivitas berdasarkan nilai ISPU |
| 4 | Kalkulator jejak karbon harian | Transportasi, listrik, LPG, makanan, dan sampah, dibandingkan dengan rata-rata nasional |
| 5 | Ranking antar kota | Urutan kualitas udara 8 kota beserta grafik batang |
| 6 | Riwayat & statistik | 10 catatan terakhir, rata-rata, terendah, tertinggi, dan jumlah kejadian wajib masker |
| 7 | Tips ramah lingkungan | Saran sesuai penyumbang emisi terbesar dari hitungan terakhir, ditambah tips umum |

**Kota yang tersedia:** Jakarta, Depok, Tangerang, Bogor, Bekasi, Pekanbaru, Pontianak, Palangka Raya.

## Cara Menjalankan

Persyaratan: **Python 3.8 atau lebih baru**. Tidak membutuhkan library tambahan.

1. Buka terminal di folder program.
2. Jalankan:
   ```
   python aqi_karbon_oop.py
   ```
3. Pilih menu dengan mengetik nomor 1-7, atau 0 untuk keluar.
4. Ikuti petunjuk di setiap fitur.

## Struktur Folder

```
aqi-karbon/
├── aqi_karbon_oop.py        program utama
├── README.md                dokumentasi ini
├── .gitignore               file yang tidak ikut di-upload
└── docs/
    └── alur_kerja_aqi_karbon.docx   penjelasan alur kerja (opsional)
```

File `riwayat_aqi.json` dibuat otomatis saat program pertama kali menyimpan hasil, sehingga tidak perlu dibuat manual.

## Struktur Kode

| Class | Peran |
|-------|-------|
| `Kota` | Menyimpan nama, provinsi, dan nilai dasar polutan; membuat data simulasi harian |
| `KategoriISPU` | Menyimpan batas, nama kategori, dampak, saran masker, dan aktivitas |
| `HasilISPU` | Hasil perhitungan ISPU: sub-indeks, nilai ISPU, parameter kritis, kategori, status wajib masker |
| `HasilKarbon` | Hasil perhitungan karbon: komponen, total, rating, selisih, proyeksi tahunan, setara pohon |
| `Kalkulator` | Class abstrak yang mewajibkan method `hitung()` |
| `KalkulatorISPU` | Menghitung sub-indeks dan ISPU akhir |
| `KalkulatorKarbon` | Menghitung emisi karbon harian |
| `Riwayat` | Membaca, menyimpan, dan menghapus riwayat di file JSON |
| `Aplikasi` | Menu utama dan ketujuh fitur |

Fungsi bantu di luar class: `input_angka()` (input angka tervalidasi), `pilih()` (menu pilihan bernomor), dan `bar()` (grafik batang teks).

### Konsep OOP yang Digunakan

- **Enkapsulasi:** atribut dibuat privat dengan dua garis bawah (misalnya `self.__nama`) dan hanya bisa dibaca melalui `@property`. Data dari luar tidak bisa mengubah isi objek secara langsung.
- **Abstraksi:** class `Kalkulator` (turunan `ABC`) mewajibkan setiap kalkulator memiliki method `hitung()`.
- **Pewarisan:** `KalkulatorISPU` dan `KalkulatorKarbon` mewarisi class `Kalkulator`.
- **Polimorfisme:** kedua kalkulator memiliki method `hitung()` dengan isi yang berbeda.

## Rumus Perhitungan

### ISPU (Permen LHK No. P.14/MENLHK/SETJEN/KUM.1/7/2020)

Sub-indeks tiap polutan dihitung dengan interpolasi linear:

$$I = \frac{I_a - I_b}{X_a - X_b}\,(X_x - X_b) + I_b$$

- $X_x$ = konsentrasi terukur
- $X_a$, $X_b$ = batas atas dan batas bawah konsentrasi pada kategori terkait
- $I_a$, $I_b$ = batas atas dan batas bawah indeks pada kategori terkait
- Jika konsentrasi melebihi batas tertinggi, sub-indeks = 500

**ISPU akhir = sub-indeks tertinggi**, dibulatkan ke bilangan bulat terdekat. Polutan penyebabnya disebut **parameter kritis**.

Batas konsentrasi (µg/m³) yang dipakai:

| Polutan | Indeks 50 | 100 | 200 | 300 | 500 |
|---------|-----------|-----|-----|-----|-----|
| PM2.5 | 15,5 | 55,4 | 150,4 | 250,4 | 500 |
| PM10 | 50 | 150 | 350 | 420 | 500 |
| SO2 | 52 | 180 | 400 | 800 | 1200 |
| CO | 4000 | 8000 | 15000 | 30000 | 45000 |
| O3 | 120 | 235 | 400 | 800 | 1000 |
| NO2 | 80 | 200 | 1130 | 2260 | 3000 |

Kategori: 0-50 Baik, 51-100 Sedang, 101-200 Tidak Sehat, 201-300 Sangat Tidak Sehat, 301+ Berbahaya.

**Contoh:** PM2.5 = 96,2 µg/m³ berada di kategori Tidak Sehat, sehingga
I = (200 - 100) / (150,4 - 55,4) × (96,2 - 55,4) + 100 = 143.

### Jejak Karbon (kg CO2e per orang per hari)

$$E_{total} = E_{transport} + E_{listrik} + E_{LPG} + E_{makanan} + E_{sampah}$$

| Komponen | Rumus | Faktor emisi |
|----------|-------|--------------|
| Transportasi | Σ (faktor × km) | Motor/ojek 0,103; mobil bensin 0,192; bus/angkot 0,089; KRL/MRT/LRT 0,041; jalan kaki/sepeda 0 |
| Listrik | kWh per bulan ÷ 30 ÷ penghuni × faktor | 0,87 kg/kWh |
| LPG | kg per bulan ÷ 30 ÷ penghuni × faktor | 3,0 kg/kg |
| Makanan | Σ (faktor × porsi) | Sapi/kambing 4,05; ayam 1,04; ikan 0,77; telur 0,50; nabati 0,30 |
| Sampah | kg × faktor | 0,45 kg/kg |

Hasil turunan:

| Keterangan | Rumus |
|------------|-------|
| Rating | Rendah (≤ 3,15), Sedang (≤ 6,3), Tinggi (≤ 12,6), Sangat Tinggi (> 12,6) |
| Selisih dari rata-rata nasional | total − 6,3 |
| Proyeksi setahun (ton) | total × 365 ÷ 1000 |
| Setara serapan pohon (hari) | total ÷ (21 ÷ 365) |

Pembanding: rata-rata emisi per orang Indonesia sekitar 6,3 kg CO2 per hari (±2,3 ton per tahun). Satu pohon menyerap sekitar 21 kg CO2 per tahun.

## Penyimpanan Data

Hasil Fitur 1, 2, dan 4 disimpan oleh class `Riwayat` ke file `riwayat_aqi.json` di folder tempat program dijalankan. Setiap catatan berisi:

```json
{
  "jenis": "ISPU",
  "label": "Depok",
  "nilai": 84,
  "kategori": "SEDANG",
  "waktu": "2026-12-04 19:29"
}
```

Riwayat dapat dilihat dan dihapus melalui Fitur 6.

## Catatan Penting

- Data kota pada Fitur 1 dan 5 adalah **sampel simulasi**: nilai dasar dikalikan faktor acak 0,85-1,15 yang sama sepanjang satu hari. Untuk kondisi nyata, gunakan Fitur 2 dengan data dari stasiun pemantau resmi (misalnya SPKU KLHK, BMKG, atau sensor sendiri).
- Faktor emisi bersifat perkiraan rata-rata. Hasil sebenarnya bergantung pada kendaraan, bauran listrik, dan kebiasaan masing-masing.
- Program ini adalah alat edukasi, bukan pengganti saran tenaga medis atau arahan resmi BPBD.

## Upload ke GitHub

1. Buat repository baru (kosong) di GitHub.
2. Buka terminal di folder program, lalu jalankan:
   ```
   git init
   git add .
   git commit -m "Sistem analisis ISPU & jejak karbon (versi OOP)"
   git branch -M main
   git remote add origin https://github.com/NAMA_USER/NAMA_REPO.git
   git push -u origin main
   ```

## Download dari GitHub

```
git clone https://github.com/NAMA_USER/NAMA_REPO.git
cd NAMA_REPO
python aqi_karbon_oop.py
```

## Referensi

- Permen LHK No. P.14/MENLHK/SETJEN/KUM.1/7/2020 tentang Indeks Standar Pencemar Udara
- DEFRA/IPCC (faktor emisi transportasi dan makanan), perkiraan faktor emisi grid listrik Indonesia
