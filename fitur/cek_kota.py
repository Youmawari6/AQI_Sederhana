def cek_kualitas_kota(self):
        Tampilan.judul("1. CEK KUALITAS UDARA KOTA")
        print(f"{Warna.ABU}  Data berupa SAMPEL simulasi. Untuk data riil pakai fitur 2.{Warna.RESET}\n")

        daftar_pilihan = [f"{k.nama} ({k.provinsi})" for k in DAFTAR_KOTA]
        nomor_pilihan = Tampilan.pilih("Pilih kota:", daftar_pilihan)
        kota = DAFTAR_KOTA[nomor_pilihan]

        Tampilan.loading("Mengambil data sensor", 1.2)
        data = ambil_data_kota(kota)

        Tampilan.loading("Menghitung sub-indeks ISPU", 1.2)
        hasil = self.ispu.hitung(data)
        Tampilan.hasil_ispu(kota.nama.upper(), data, hasil)

        catatan = {
            "jenis": "ISPU",
            "label": kota.nama,
            "nilai": hasil.ispu,
            "kategori": hasil.kategori.nama,
        }
        self.riwayat.simpan(catatan)



def jalankan():
    print("\n== 1. CEK KUALITAS UDARA KOTA (data simulasi) ==")
    daftar = list(KOTA)
    kota = daftar[pilih("Pilih kota:", daftar)]
    tampil_hasil_ispu(kota, data_kota(kota))
