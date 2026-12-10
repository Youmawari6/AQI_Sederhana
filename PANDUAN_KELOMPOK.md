# Panduan Kerja Kelompok

Program ini dikerjakan oleh **7 anggota**. Setiap anggota bertanggung jawab atas **1 fitur** (1 file di folder `fitur/`). Kolaborasi dilakukan lewat GitHub dengan **branch** dan **Pull Request**.

## Pembagian Tugas

| No | Fitur | File | Penanggung jawab | Branch |
|----|-------|------|------------------|--------|
| 1 | Cek kualitas udara kota | `fitur/cek_kota.py` | Ketua (+ `main.py`, folder `inti/`) | `fitur-1-cek-kota` |
| 2 | Hitung ISPU dari data sendiri | `fitur/hitung_manual.py` | Anggota 2 | `fitur-2-hitung-manual` |
| 3 | Panduan kesehatan & masker | `fitur/panduan_masker.py` | Anggota 3 | `fitur-3-panduan-masker` |
| 4 | Kalkulator jejak karbon harian | `fitur/jejak_karbon.py` | Anggota 4 | `fitur-4-jejak-karbon` |
| 5 | Ranking kualitas udara antar kota | `fitur/ranking.py` | Anggota 5 | `fitur-5-ranking` |
| 6 | Riwayat & statistik | `fitur/statistik.py` | Anggota 6 | `fitur-6-statistik` |
| 7 | Tips kurangi karbon & cegah karhutla | `fitur/tips.py` | Anggota 7 | `fitur-7-tips` |

Ganti "Anggota 2" dan seterusnya dengan nama dan username GitHub masing-masing.

### Bagian bersama (dipegang ketua)

| File | Isi | Dipakai oleh fitur |
|------|-----|--------------------|
| `main.py` | Menu utama, memanggil `jalankan()` tiap fitur | Semua |
| `inti/data.py` | Konstanta: batas polutan, kategori, faktor emisi, data 8 kota, nama file riwayat | Semua |
| `inti/hitung.py` | Semua rumus: `sub_indeks`, `hitung_ispu`, `cari_kategori`, `hitung_karbon`, `rating_karbon`, `data_kota` | 1, 2, 3, 4, 5 |
| `inti/riwayat.py` | `muat_riwayat`, `simpan_riwayat` (file JSON) | 1, 2, 4, 6 |
| `inti/tampilan.py` | `input_angka`, `pilih`, `bar`, `tampil_hasil_ispu` (menampilkan hasil ISPU **dan** menyimpannya ke riwayat) | Semua |

### Bentuk wajib setiap file fitur

Agar bisa dipanggil dari menu, setiap file di folder `fitur/` **wajib** punya dua hal:

```python
JUDUL = "Nama fitur di menu"

def jalankan():
    ...
```

`main.py` hanya memanggil `fitur.JUDUL` dan `fitur.jalankan()`. Di dalam file kamu, boleh menambah fungsi bantu sendiri.

### Ketergantungan antar fitur

- Fitur 1 dan 2 sama-sama memakai `tampil_hasil_ispu()` di `inti/tampilan.py`. Fungsi ini sudah ikut menyimpan hasil ke riwayat, jadi kedua fitur tidak perlu memanggil `simpan_riwayat()` lagi.
- Fitur 7 berdiri sendiri, tidak bergantung pada fitur lain.
- Fitur 6 membaca (dan bisa menghapus) file yang ditulis oleh Fitur 1, 2, dan 4. Format catatan (`jenis`, `label`, `nilai`, `kategori`, `waktu`) jangan diubah tanpa diskusi.

## Aturan Kerja

1. **Hanya ubah file milik sendiri.** Perlu mengubah `main.py` atau folder `inti/`? Sampaikan ke ketua, jangan diubah langsung.
2. **Jangan bekerja langsung di branch `main`.** Selalu kerjakan di branch fitur masing-masing.
3. **Tes dulu sebelum push:** jalankan `python main.py` dan coba fitur kamu sampai selesai tanpa error.
4. **Satu Pull Request untuk satu fitur.** Ketua memeriksa lalu melakukan merge.
5. **Pesan commit jelas**, misalnya `Fitur 3: tambah catatan kelompok sensitif`.

## Langkah untuk Ketua (sekali di awal)

1. Buat repository baru (kosong) di GitHub.
2. Upload kode awal dari folder ini:
   ```
   git init
   git add .
   git commit -m "Struktur awal program ISPU & jejak karbon"
   git branch -M main
   git remote add origin https://github.com/NAMA_USER/NAMA_REPO.git
   git push -u origin main
   ```
3. Undang 6 anggota sebagai **collaborator** melalui menu Settings repository di GitHub, menggunakan username GitHub masing-masing.
4. (Disarankan) Lindungi branch `main` supaya perubahan hanya bisa masuk lewat Pull Request.

## Langkah untuk Setiap Anggota

**1. Ambil kode (sekali saja)**
```
git clone https://github.com/NAMA_USER/NAMA_REPO.git
cd NAMA_REPO
```

**2. Buat branch fitur kamu** (contoh untuk anggota 3)
```
git checkout -b fitur-3-panduan-masker
```

**3. Kerjakan dan tes file kamu**
```
python main.py
```

**4. Simpan dan kirim ke GitHub**
```
git add fitur/panduan_masker.py
git commit -m "Fitur 3: perbaiki tabel kategori"
git push -u origin fitur-3-panduan-masker
```

**5. Buat Pull Request** di halaman repository GitHub: pilih branch kamu, tulis apa yang diubah, lalu kirim. Tunggu ketua memeriksa dan melakukan merge.

**6. Ambil perubahan terbaru dari anggota lain** (lakukan sebelum mulai kerja setiap hari)
```
git checkout main
git pull
git checkout fitur-3-panduan-masker
git merge main
```

## Kalau Terjadi Konflik

Konflik muncul jika dua orang mengubah baris yang sama di file yang sama. Karena setiap anggota memegang file sendiri, konflik seharusnya jarang. Jika muncul:

1. Buka file yang konflik, cari tanda `<<<<<<<`, `=======`, dan `>>>>>>>`.
2. Pilih atau gabungkan bagian yang benar, lalu hapus ketiga tanda itu.
3. Jalankan `python main.py` untuk memastikan program masih berjalan.
4. `git add <file>` lalu `git commit`.

Ragu? Tanyakan ke ketua sebelum melakukan push.
