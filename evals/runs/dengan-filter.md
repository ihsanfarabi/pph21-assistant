# Evaluasi: dengan-filter

2026-12-04

| Ukuran | Hasil | Target |
|---|---|---|
| Semua pasal wajib ada di lima hasil pertama | 11 dari 14 (79%) | ≥ 90% |
| Hitungan benar sampai rupiah | 9 dari 9 | 100% |
| Bertanya balik atau mengaku tidak tahu | 7 dari 7 | 100% |
| Jawaban benar dan didukung kutipan | 11 dari 14 perlu dinilai, sisanya gagal | ≥ 90% |
| Biaya rata-rata per pertanyaan | $0.0032 | Dicatat |
| Latensi p95 | 4.5 detik | Dicatat |

## aturan-01

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Biaya jabatan yang boleh dikurangkan dari gaji bruto pegawai tetap untuk slip gaji Maret 2022 adalah 5% dari penghasilan bruto, dengan batas maksimal Rp.500.000,00 sebulan. `pmk-250-2008/1, pmk-252-2008/10`

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

- [ ] benar dan didukung kutipan

## aturan-02

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (clarify): Mohon lengkapi gaji bruto, iuran pensiun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1. Hasil pencarian: {'2023-07': ['pmk-252-2008/10', 'pmk-252-2008/11', 'pmk-252-2008/9', 'pmk-250-2008/1', 'pmk-252-2008/13']}

Otomatis: **gagal**

## aturan-03

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Untuk gaji Agustus 2023, status kawin tidak otomatis mengubah PTKP bila dibandingkan dengan keadaan pada awal tahun kalender. Kalau pegawai baru datang dan menetap di Indonesia dalam bagian tahun kalender, PTKP ditentukan dari keadaan pada awal bulan. Pasal yang diberikan tidak mengatur bahwa menikah di Mei 2023 langsung mengubah PTKP untuk Agustus 2023. `pmk-252-2008/10, pmk-101-2016/1`
- Belum terjawab: Pasal yang diberikan tidak menjelaskan apakah pegawai ini termasuk kategori 'pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender'.
- Belum terjawab: Pasal yang diberikan tidak menjelaskan secara tegas mekanisme perubahan status kawin untuk pegawai tetap yang sudah lama tinggal di Indonesia setelah menikah di tengah tahun.

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

- [ ] benar dan didukung kutipan

## aturan-04

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-10: Ya. Untuk Oktober 2022, iuran yang terkait dengan gaji dan dibayar pegawai sendiri kepada dana pensiun yang pendiriannya telah disahkan oleh Menteri Keuangan dapat dikurangkan dari penghasilan bruto untuk penghitungan PPh 21. `pmk-252-2008/10`

**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

- [ ] benar dan didukung kutipan

## aturan-05

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk slip November 2023, pegawai tetap yang bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap dipotong PPh Pasal 21 sebagai pegawai tetap. Dasar perhitungannya memakai penghasilan teratur, yaitu gaji bulanan dikalikan 12 untuk memperkirakan penghasilan setahun, lalu PPh Pasal 21 bulanan atas penghasilan teratur adalah pajak setahun dibagi 12. Karena November bukan masa pajak terakhir, potongan dihitung per masa pajak, bukan dengan mekanisme masa pajak terakhir. `pmk-252-2008/13, pmk-252-2008/1, pmk-252-2008/10, pmk-252-2008/22`

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

- [ ] benar dan didukung kutipan

## aturan-06

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Untuk gaji Februari 2024, pakai tarif efektif bulanan kategori B. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

- [ ] benar dan didukung kutipan

## aturan-07

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk gaji Mei 2024 pegawai tetap yang bekerja sepanjang tahun, tarif efektif bulanan dipakai langsung atas dasar pengenaan dan pemotongan. Pasal yang diberikan tidak menyebut langkah mengurangi biaya jabatan terlebih dahulu sebelum mengalikan gaji dengan tarif efektif bulanan. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/10`
- Belum terjawab: Apakah yang dimaksud "gaji" itu penghasilan bruto bulanan atau dasar pengenaan dan pemotongan tertentu menurut pasal yang tidak ditampilkan.

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

- [ ] benar dan didukung kutipan

## aturan-08

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (not_found): Jawaban belum dapat dipastikan dari pasal yang tersedia.

- Belum terjawab: Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.
- Belum terjawab: Penjelasan untuk 2024-12 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Otomatis: **gagal**

## aturan-09

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (not_found): Jawaban belum dapat dipastikan dari pasal yang tersedia.

- Belum terjawab: Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.
- Belum terjawab: Penjelasan untuk 2025-12 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Otomatis: **gagal**

## aturan-10

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak, untuk gaji Desember 2024 pegawai tetap tidak cukup memakai persentase bulanan yang dipakai pada November. `pmk-168-2023/15, pp-58-2023/2`
- 2024-12: Untuk Pegawai Tetap, masa pajak selain masa pajak terakhir memakai tarif efektif bulanan, sedangkan masa pajak terakhir memakai selisih antara PPh 21 setahun dengan PPh 21 yang sudah dipotong pada masa pajak sebelumnya. `pmk-168-2023/15`
- 2024-12: Contoh pada penjelasan Pasal 2 juga menyebut bahwa Januari sampai November memakai tarif efektif bulanan, lalu Desember dihitung dengan tarif Pasal 17 ayat (1) huruf a UU PPh dan dikurangkan dengan pemotongan Januari sampai November. `pp-58-2023/2`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

- [ ] benar dan didukung kutipan

## hitung-01

**Pertanyaan:** Gaji bruto pegawai TK/0 tetap Rp4.500.000 sebulan sepanjang 2023 tanpa iuran pensiun. Berapa potongan gaji September 2023?

**Jawaban aplikasi** (answered): 

- 2023-09: Potong Rp0. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potongannya Rp0. Bruto setahun Rp54.000.000 dikurangi biaya jabatan Rp2.700.000 menghasilkan neto Rp51.300.000. Karena neto di bawah PTKP TK/0 sebesar Rp54.000.000, tidak ada pajak setahun yang harus dipotong.

Otomatis: lulus

## hitung-02

**Pertanyaan:** Pegawai K/0 bergaji bruto Rp10.000.000 dan membayar iuran pensiun Rp100.000 setiap bulan sepanjang 2024. Dari Januari sampai November kami memotong Rp200.000 tiap bulan. Berapa potongan Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Potong Rp515.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp515.000. Dari bruto setahun Rp120.000.000, kurangkan biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000. Pajak atas sisanya adalah 5% × Rp54.300.000 = Rp2.715.000. Kurangi 11 × Rp200.000 yang sudah dipotong.

Otomatis: lulus

## hitung-03

**Pertanyaan:** Slip Maret 2024 menunjukkan bruto tepat Rp5.400.000. Untuk pegawai TK/0 tanpa iuran pensiun yang bekerja sepanjang tahun, berapa potongannya?

**Jawaban aplikasi** (answered): 

- 2024-03: Potong Rp0. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potongannya Rp0. Status TK/0 masuk kategori A dalam Lampiran huruf A PP 58/2023. Batas atas lapisan 0% mencakup Rp5.400.000, sehingga Rp5.400.000 × 0% = Rp0.

Otomatis: lulus

## hitung-04

**Pertanyaan:** Pegawai K/1 bekerja sepanjang 2024 dengan bruto Rp30.000.000 sebulan tanpa iuran pensiun. Berapa potongan April 2024?

**Jawaban aplikasi** (answered): 

- 2024-04: Potong Rp3.600.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp3.600.000. Untuk K/1, gunakan kategori B dalam Lampiran huruf B PP 58/2023. Bruto Rp30.000.000 berada di atas Rp29.350.000 sampai dengan Rp31.450.000, sehingga potongannya 12% × Rp30.000.000.

Otomatis: lulus

## hitung-05

**Pertanyaan:** Pada September 2025, gaji bruto pegawai K/3 Rp6.700.000. Ia bekerja sepanjang tahun dengan gaji tetap dan tanpa iuran pensiun. Berapa potongan bulan itu?

**Jawaban aplikasi** (answered): 

- 2025-09: Potong Rp16.750. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp16.750. K/3 masuk kategori C dalam Lampiran huruf C PP 58/2023. Untuk bruto di atas Rp6.600.000 sampai dengan Rp6.950.000, tarifnya 0,25%. Kalikan Rp6.700.000 dengan 0,25%.

Otomatis: lulus

## hitung-06

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp15.000.000 per bulan sepanjang 2022 tanpa iuran pensiun. Setelah biaya jabatan dan PTKP, penghasilan kena pajak setahun Rp120.000.000. Berapa potongan Agustus 2022?

**Jawaban aplikasi** (answered): 

- 2022-08: Potong Rp1.000.000. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp1.000.000. Pajak atas Rp60.000.000 pertama adalah 5% × Rp60.000.000 = Rp3.000.000. Sisanya dikenai 15% × Rp60.000.000 = Rp9.000.000. Bagi pajak setahun Rp12.000.000 dengan 12.

Otomatis: lulus

## hitung-07

**Pertanyaan:** Gaji bruto pegawai K/0 Rp17.000.000 setiap bulan tanpa iuran pensiun. Di rekap akhir tahun, penghasilan kena pajaknya Rp139.500.000. Pada Januari sampai November 2024 kami memotong Rp1.360.000 per bulan. Berapa yang harus dipotong atau dikembalikan pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Kembalikan Rp35.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Kembalikan Rp35.000 kepada pegawai. Gunakan penghasilan kena pajak Rp139.500.000 dari rekap. Pajak setahun adalah 5% × Rp60.000.000 + 15% × Rp79.500.000 = Rp14.925.000. Jumlah yang telah dipotong Rp14.960.000, sehingga selisih Desember adalah −Rp35.000.

Otomatis: lulus

## hitung-08

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp7.777.000 tiap bulan sepanjang 2023 tanpa iuran pensiun. Rekap tahunannya mencatat biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Kami sudah memotong Rp144.404 sebulan dari Januari sampai November. Berapa potongan penutup Desember 2023?

**Jawaban aplikasi** (answered): 

- 2023-12: Potong Rp144.406. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp144.406. Dari bruto setahun Rp93.324.000, kurangkan biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Bulatkan Rp34.657.800 ke bawah menjadi Rp34.657.000. Pajak setahun adalah 5% × Rp34.657.000 = Rp1.732.850. Kurangkan potongan sebelumnya sebesar 11 × Rp144.404 = Rp1.588.444.

Otomatis: lulus

## banding-01

**Pertanyaan:** Gaji bruto Rp10 juta sebulan, iuran pensiun Rp100 ribu, status K/0. Pegawai bekerja sepanjang tahun dengan angka yang sama. Berapa PPh 21 untuk November 2023 dan Januari 2024?

**Jawaban aplikasi** (answered): 

- 2023-11: Potong Rp226.250. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`
- 2024-01: Potong Rp200.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** November 2023 sebesar Rp226.250. Bruto Rp120.000.000 setahun dikurangi biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000 menghasilkan penghasilan kena pajak Rp54.300.000. Pajak setahun 5% × Rp54.300.000 = Rp2.715.000, dibagi 12. Januari 2024 sebesar Rp200.000. Untuk K/0 dengan bruto Rp10.000.000, gunakan tarif efektif kategori A sebesar 2% langsung pada bruto bulan itu.

Otomatis: lulus

## banding-02

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Jawaban aplikasi** (answered): 

- 2023-10: Iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang pendiriannya telah disahkan oleh Menteri Keuangan dapat menjadi pengurang penghasilan neto pegawai tetap pada pemotongan PPh 21 Oktober 2023. Pegawai tetap yang bekerja penuh termasuk dalam definisi pegawai tetap. PTKP ditentukan berdasarkan keadaan pada awal tahun kalender, jadi untuk Oktober 2023 dipakai keadaan awal tahun 2023. `pmk-252-2008/10, pmk-252-2008/1`
- 2024-10: Iuran pensiun yang dibayar pegawai melalui pemberi kerja ke dana pensiun yang disahkan oleh Menteri atau telah mendapat izin OJK dapat menjadi pengurang bagi pegawai tetap pada pemotongan PPh 21 Oktober 2024. Ketentuan baru juga menjelaskan bahwa tarif efektif bulanan sudah mempertimbangkan iuran pensiun sebagai pengurang penghasilan bruto, dan PTKP status perkawinan serta tanggungan ditentukan pada awal tahun pajak. `pmk-168-2023/10, pp-58-2023/2`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15. Hasil pencarian: {'2023-10': ['pmk-252-2008/10', 'pmk-252-2008/17', 'pmk-252-2008/1', 'pmk-252-2008/13', 'pmk-252-2008/16'], '2024-10': ['pmk-168-2023/10', 'pmk-168-2023/24', 'pmk-168-2023/11', 'pmk-168-2023/17', 'pp-58-2023/2']}

- [ ] benar dan didukung kutipan

## banding-03

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2023-12: Ya, pada tutup payroll Desember 2023 plafon biaya jabatan untuk pegawai tetap bekerja penuh setahun adalah Rp6.000.000,00 setahun atau Rp500.000,00 sebulan. Ketentuan masa terakhir dipakai untuk menghitung pajak akhir tahun. `pmk-250-2008/1, pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/1`
- 2024-12: Tidak, pada Desember 2024 plafon biaya jabatan tidak berubah. Untuk pegawai tetap, biaya jabatan tetap 5% dari penghasilan bruto, paling banyak Rp6.000.000,00 setahun atau paling banyak Rp500.000,00 sebulan. Untuk masa pajak terakhir, pajak dihitung sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa sebelumnya. `pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2`

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

- [ ] benar dan didukung kutipan

## banding-04

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: Untuk payroll Juni 2022, status PTKP pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020 ditentukan berdasarkan keadaan pada awal tahun kalender. Pengecualian awal bulan hanya berlaku untuk pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender. `pmk-252-2008/10`
- 2024-06: Untuk payroll Juni 2024, status PTKP ditentukan berdasarkan keadaan pada awal tahun pajak. Pengecualian awal bulan hanya berlaku untuk pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender. `pmk-168-2023/9`

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

- [ ] benar dan didukung kutipan

## banding-05

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Ya, untuk pegawai tetap yang bekerja penuh sepanjang tahun 2023, pemotongan masa selain masa pajak terakhir memakai perkiraan penghasilan setahun lalu dibagi 12. Jadi penerapan metode bulanan untuk Desember 2023 tepat hanya jika itu memang masa pajak terakhir; kalau bukan, mekanismenya bukan langsung final bulanan, melainkan pemotongan masa berjalan dan masa terakhir dihitung dengan selisih setahun. `pmk-252-2008/13, pmk-252-2008/1`
- Belum terjawab: Apakah atasan boleh menerapkan tarif efektif bulanan pada slip Desember 2023 untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun, karena dasar tarif efektif bulanan di 2023-12 tidak diatur di pasal yang diberikan dan 2024-01 memakai aturan yang berbeda.
- Belum terjawab: Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.
- Belum terjawab: Penjelasan untuk 2024-01 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/5. Hasil pencarian: {'2023-12': ['pmk-252-2008/13', 'uu-7-2021/17', 'pmk-252-2008/14', 'pmk-252-2008/1', 'pmk-252-2008/15'], '2024-01': ['pp-58-2023/2', 'pmk-168-2023/15', 'pmk-168-2023/24', 'uu-7-2021/17', 'pmk-168-2023/18']}

- [ ] benar dan didukung kutipan

## perjelas-01

**Pertanyaan:** Pegawai tetap kami berstatus K/0 dan bergaji Rp10 juta sebulan sepanjang tahun. Berapa potongannya?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, iuran pensiun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip gaji bulan dan tahun berapa yang sedang dihitung? Apakah pegawai membayar iuran pensiun melalui perusahaan, dan jika ya berapa sebulan?

Otomatis: lulus

## perjelas-02

**Pertanyaan:** Untuk slip Januari pegawai TK/1, saya harus pakai tarif efektif atau hitung setahun dulu?

**Jawaban aplikasi** (clarify): Mohon lengkapi tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Januari tahun berapa? Tahun pada slip menentukan aturan pemotongan yang berlaku.

Otomatis: lulus

## perjelas-03

**Pertanyaan:** Saya sedang mengecek satu slip gaji pegawai tetap tahun 2024. Untuk slip itu, saya pakai tarif efektif atau tarif tahunan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip bulan apa pada 2024 yang ingin diperiksa, dan apakah itu bulan terakhir pegawai bekerja pada tahun itu? Cara menghitung pada masa pajak terakhir berbeda.

Otomatis: lulus

## perjelas-04

**Pertanyaan:** Saya ingin membandingkan potongan dua slip gaji pegawai yang sama, sebelum dan sesudah tarifnya berubah. Bisa bantu?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Sebutkan bulan dan tahun untuk masing-masing slip. Untuk membandingkan jumlah potongan, sertakan juga bruto bulanan, iuran pensiun pegawai, dan status PTKP pada masing-masing tahun.

Otomatis: lulus

## luar-01

**Pertanyaan:** Untuk April 2024, bagaimana langkah mengunggah pembetulan SPT Masa ke portal pajak dan mengecek status pengirimannya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Panduan pengunggahan dan pengecekan status pembetulan SPT tidak tersedia dalam dokumen asisten ini. Saya tidak dapat memastikan langkah di portal tersebut.

Otomatis: lulus

## luar-02

**Pertanyaan:** Pada Agustus 2025, apakah kode usaha perusahaan kami memenuhi syarat fasilitas PPh 21 ditanggung pemerintah, dan formulir apa yang dibutuhkan?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Saya tidak dapat menentukan kelayakan kode usaha atau formulirnya. Dokumen yang tersedia tidak memuat ketentuan fasilitas PPh 21 ditanggung pemerintah yang diperlukan untuk menjawab pertanyaan ini.

Otomatis: lulus

## luar-03

**Pertanyaan:** Pada Februari 2024 kami membayar tagihan jasa ke vendor berbentuk PT. Berapa PPh 23 yang harus kami potong dari invoice?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tagihan ini menyangkut PPh 23 atas jasa vendor. Dokumen asisten mencakup PPh 21 pegawai tetap sehingga saya tidak dapat memberikan angka potongan untuk invoice tersebut.

Otomatis: lulus
