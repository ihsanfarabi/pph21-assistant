# Evaluasi: cari-rerank

2026-12-07

- arm: rag
- retrieval: rerank
- reps: 3
- berkas soal: questions.yaml, new_questions.yaml (24 soal)
- filter masa pajak: aktif
- mode: pencarian saja
- Biaya mencakup token model. Biaya embedding tidak dihitung.

| Ukuran | Hasil | Target |
|---|---|---|
| Semua pasal wajib ada di lima hasil pertama | 63 dari 72 (88%) | ≥ 90% |
| Biaya pencarian rata-rata per pertanyaan | $0.013480 | Dicatat |
| Latensi pencarian p95 | 12.4 detik | Dicatat |

## aturan-01 (ulangan 1)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Hasil pencarian per masa pajak:**

- 2022-03: pmk-250-2008/1, pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/2, pmk-252-2008/11

## aturan-01 (ulangan 2)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Hasil pencarian per masa pajak:**

- 2022-03: pmk-250-2008/1, pmk-252-2008/10, pmk-250-2008/2, pmk-252-2008/11, pmk-252-2008/1

## aturan-01 (ulangan 3)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Hasil pencarian per masa pajak:**

- 2022-03: pmk-250-2008/1, pmk-252-2008/10, pmk-250-2008/2, pmk-252-2008/11, pmk-252-2008/1

## aturan-02 (ulangan 1)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/13, pmk-252-2008/11, pmk-250-2008/1

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1.

## aturan-02 (ulangan 2)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/10, pmk-101-2016/2, pmk-252-2008/22, pmk-252-2008/9, pmk-252-2008/11

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1.

## aturan-02 (ulangan 3)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/10, pmk-101-2016/2, pmk-252-2008/11, pmk-252-2008/9, pmk-250-2008/1

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1.

## aturan-03 (ulangan 1)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Hasil pencarian per masa pajak:**

- 2023-08: pmk-252-2008/10, pmk-252-2008/22, pmk-101-2016/1, pmk-252-2008/12, pmk-252-2008/11

## aturan-03 (ulangan 2)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Hasil pencarian per masa pajak:**

- 2023-08: pmk-252-2008/10, pmk-252-2008/22, pmk-101-2016/1, pmk-252-2008/12, pmk-252-2008/11

## aturan-03 (ulangan 3)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Hasil pencarian per masa pajak:**

- 2023-08: pmk-252-2008/10, pmk-252-2008/22, pmk-101-2016/1, pmk-252-2008/9, pmk-252-2008/12

## aturan-04 (ulangan 1)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Hasil pencarian per masa pajak:**

- 2022-10: pmk-252-2008/10, pmk-252-2008/8, pmk-252-2008/17, pmk-252-2008/18, pmk-252-2008/13

## aturan-04 (ulangan 2)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Hasil pencarian per masa pajak:**

- 2022-10: pmk-252-2008/10, pmk-252-2008/8, pmk-252-2008/17, pmk-252-2008/18, pmk-252-2008/13

## aturan-04 (ulangan 3)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Hasil pencarian per masa pajak:**

- 2022-10: pmk-252-2008/10, pmk-252-2008/8, pmk-252-2008/1, pmk-250-2008/1, pmk-252-2008/21

## aturan-05 (ulangan 1)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Hasil pencarian per masa pajak:**

- 2023-11: pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/22, pmk-250-2008/1

## aturan-05 (ulangan 2)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Hasil pencarian per masa pajak:**

- 2023-11: pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/5, uu-7-2021/17, pmk-252-2008/1

## aturan-05 (ulangan 3)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Hasil pencarian per masa pajak:**

- 2023-11: pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/5, uu-7-2021/17, pmk-252-2008/22

## aturan-06 (ulangan 1)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Hasil pencarian per masa pajak:**

- 2024-02: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/9, pmk-168-2023/18, pmk-168-2023/16

## aturan-06 (ulangan 2)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Hasil pencarian per masa pajak:**

- 2024-02: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/9, pmk-168-2023/18, pmk-168-2023/16

## aturan-06 (ulangan 3)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Hasil pencarian per masa pajak:**

- 2024-02: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/9, pmk-168-2023/5, pmk-168-2023/18

## aturan-07 (ulangan 1)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Hasil pencarian per masa pajak:**

- 2024-05: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/10, pmk-168-2023/18, pmk-168-2023/16

## aturan-07 (ulangan 2)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Hasil pencarian per masa pajak:**

- 2024-05: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/18

## aturan-07 (ulangan 3)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Hasil pencarian per masa pajak:**

- 2024-05: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/18

## aturan-08 (ulangan 1)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/8, uu-7-2021/17, pmk-168-2023/15, pmk-168-2023/17, pmk-168-2023/10

## aturan-08 (ulangan 2)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/17, pmk-168-2023/10, pmk-168-2023/18

## aturan-08 (ulangan 3)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/8, uu-7-2021/17, pmk-168-2023/15, pmk-168-2023/17, pmk-168-2023/10

## aturan-09 (ulangan 1)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Hasil pencarian per masa pajak:**

- 2025-12: pmk-168-2023/21, pmk-168-2023/1, pmk-168-2023/15, pmk-168-2023/18, pmk-168-2023/10

## aturan-09 (ulangan 2)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Hasil pencarian per masa pajak:**

- 2025-12: pmk-168-2023/21, pmk-168-2023/1, pmk-168-2023/15, pmk-168-2023/18, pmk-168-2023/10

## aturan-09 (ulangan 3)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Hasil pencarian per masa pajak:**

- 2025-12: pmk-168-2023/21, pmk-168-2023/1, pmk-168-2023/15, pmk-168-2023/18, pmk-168-2023/10

## aturan-10 (ulangan 1)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/15, pmk-168-2023/19, pp-58-2023/2, pmk-168-2023/21, pmk-168-2023/12

## aturan-10 (ulangan 2)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/19, pmk-168-2023/5, pmk-168-2023/8

## aturan-10 (ulangan 3)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/15, pmk-168-2023/19, pp-58-2023/2, pmk-168-2023/12, pmk-168-2023/18

## banding-02 (ulangan 1)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Hasil pencarian per masa pajak:**

- 2023-10: pmk-252-2008/10, pmk-252-2008/8, pmk-252-2008/9, pmk-252-2008/13, pmk-252-2008/22
- 2024-10: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/19, pmk-168-2023/1

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/2.

## banding-02 (ulangan 2)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Hasil pencarian per masa pajak:**

- 2023-10: pmk-252-2008/10, pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/21, pmk-252-2008/9
- 2024-10: pmk-168-2023/10, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/19

## banding-02 (ulangan 3)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Hasil pencarian per masa pajak:**

- 2023-10: pmk-252-2008/10, pmk-252-2008/13, pmk-252-2008/21, pmk-252-2008/1, pmk-252-2008/17
- 2024-10: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/19, pmk-168-2023/1

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/2.

## banding-03 (ulangan 1)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-250-2008/1, pmk-252-2008/10, pmk-252-2008/13, pmk-252-2008/1, pmk-250-2008/2
- 2024-12: pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/19, pmk-168-2023/24

## banding-03 (ulangan 2)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-250-2008/1, pmk-252-2008/10, pmk-252-2008/13, pmk-252-2008/1, pmk-250-2008/2
- 2024-12: pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/19, pmk-168-2023/8, pmk-168-2023/25

## banding-03 (ulangan 3)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-250-2008/1, pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/1, pmk-250-2008/2
- 2024-12: pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/25, pmk-168-2023/24, pp-58-2023/2

## banding-04 (ulangan 1)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Hasil pencarian per masa pajak:**

- 2022-06: pmk-252-2008/10, pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/11, pmk-252-2008/1
- 2024-06: pmk-168-2023/9, pp-58-2023/5, pmk-168-2023/25, pp-58-2023/2, pmk-168-2023/17

## banding-04 (ulangan 2)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Hasil pencarian per masa pajak:**

- 2022-06: pmk-252-2008/10, pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/11, pmk-252-2008/1
- 2024-06: pmk-168-2023/9, pmk-168-2023/1, pmk-168-2023/25, pp-58-2023/5, pp-58-2023/2

## banding-04 (ulangan 3)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Hasil pencarian per masa pajak:**

- 2022-06: pmk-252-2008/10, pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/11, pmk-252-2008/1
- 2024-06: pmk-168-2023/9, pmk-168-2023/1, pmk-168-2023/25, pp-58-2023/2, pmk-168-2023/17

## banding-05 (ulangan 1)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/22, pmk-252-2008/1, pmk-252-2008/5
- 2024-01: pmk-168-2023/15, pmk-168-2023/25, pmk-168-2023/1, pmk-168-2023/13, pp-58-2023/2

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/5.

## banding-05 (ulangan 2)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/13, pmk-252-2008/1, pmk-252-2008/10, pmk-252-2008/22, uu-7-2021/17
- 2024-01: pmk-168-2023/25, pmk-168-2023/15, pmk-168-2023/1, pp-58-2023/5, pp-58-2023/2

## banding-05 (ulangan 3)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/13, pmk-252-2008/1, uu-7-2021/17, pmk-252-2008/22, pmk-252-2008/5
- 2024-01: pmk-168-2023/25, pp-58-2023/5, pmk-168-2023/1, pmk-168-2023/21, pp-58-2023/2

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

## baru-01 (ulangan 1)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Hasil pencarian per masa pajak:**

- 2024-07: pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/5, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

## baru-01 (ulangan 2)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Hasil pencarian per masa pajak:**

- 2024-07: pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/18

## baru-01 (ulangan 3)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Hasil pencarian per masa pajak:**

- 2024-07: pmk-168-2023/10, pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/5

## baru-02 (ulangan 1)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Hasil pencarian per masa pajak:**

- 2025-03: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/5, pmk-168-2023/20, pmk-168-2023/7

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

## baru-02 (ulangan 2)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Hasil pencarian per masa pajak:**

- 2025-03: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/19, pmk-168-2023/20

## baru-02 (ulangan 3)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Hasil pencarian per masa pajak:**

- 2025-03: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/7

## baru-03 (ulangan 1)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Hasil pencarian per masa pajak:**

- 2024-09: pmk-168-2023/9, pmk-101-2016/1, pp-58-2023/2, pmk-168-2023/18, pmk-168-2023/17

## baru-03 (ulangan 2)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Hasil pencarian per masa pajak:**

- 2024-09: pmk-168-2023/9, pmk-101-2016/1, pp-58-2023/2, pmk-168-2023/18, pmk-168-2023/17

## baru-03 (ulangan 3)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Hasil pencarian per masa pajak:**

- 2024-09: pmk-168-2023/9, pmk-101-2016/1, pp-58-2023/2, pmk-168-2023/18, pmk-168-2023/17

## baru-04 (ulangan 1)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Hasil pencarian per masa pajak:**

- 2023-04: pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/1, pmk-252-2008/3

## baru-04 (ulangan 2)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Hasil pencarian per masa pajak:**

- 2023-04: pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/1, pmk-252-2008/3

## baru-04 (ulangan 3)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Hasil pencarian per masa pajak:**

- 2023-04: pmk-252-2008/22, pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/1, pmk-252-2008/3

## baru-05 (ulangan 1)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Hasil pencarian per masa pajak:**

- 2024-08: pmk-168-2023/19, pmk-168-2023/18, pmk-168-2023/21, pmk-168-2023/15, pp-58-2023/2

## baru-05 (ulangan 2)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Hasil pencarian per masa pajak:**

- 2024-08: pmk-168-2023/19, pmk-168-2023/20, pmk-168-2023/18, pmk-168-2023/21, pmk-168-2023/15

## baru-05 (ulangan 3)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Hasil pencarian per masa pajak:**

- 2024-08: pmk-168-2023/19, pmk-168-2023/20, pmk-168-2023/18, pmk-168-2023/21, pmk-168-2023/15

## baru-06 (ulangan 1)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Hasil pencarian per masa pajak:**

- 2022-05: uu-7-2021/17, pmk-250-2008/1, pmk-252-2008/14, pmk-101-2016/1, pmk-252-2008/15

## baru-06 (ulangan 2)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Hasil pencarian per masa pajak:**

- 2022-05: uu-7-2021/17, pmk-252-2008/13, pmk-252-2008/22, pmk-252-2008/9, pmk-252-2008/10

## baru-06 (ulangan 3)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Hasil pencarian per masa pajak:**

- 2022-05: uu-7-2021/17, pmk-250-2008/1, pmk-252-2008/14, pmk-101-2016/1, pmk-252-2008/15

## baru-07 (ulangan 1)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/12, pmk-168-2023/24

## baru-07 (ulangan 2)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2, pmk-168-2023/12

## baru-07 (ulangan 3)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Hasil pencarian per masa pajak:**

- 2024-12: pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2, pmk-168-2023/12

## baru-08 (ulangan 1)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Hasil pencarian per masa pajak:**

- 2024-02: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/20, uu-7-2021/17, pmk-168-2023/18

## baru-08 (ulangan 2)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Hasil pencarian per masa pajak:**

- 2024-02: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/20, pmk-168-2023/18, uu-7-2021/17

## baru-08 (ulangan 3)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Hasil pencarian per masa pajak:**

- 2024-02: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/20, pp-58-2023/5, pmk-168-2023/23

## baru-09 (ulangan 1)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/8, pmk-252-2008/21, pmk-252-2008/13, pmk-252-2008/5, pmk-252-2008/10
- 2024-12: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/18

## baru-09 (ulangan 2)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/8, pmk-252-2008/9, pmk-252-2008/13, pmk-252-2008/21, pmk-252-2008/10
- 2024-12: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/20, pp-58-2023/2

## baru-09 (ulangan 3)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/8, pmk-252-2008/9, pmk-252-2008/5, pmk-252-2008/10, pmk-252-2008/13
- 2024-12: pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/18

## baru-10 (ulangan 1)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/13, pmk-252-2008/9, pmk-252-2008/10, pmk-250-2008/1, uu-7-2021/17
- 2024-07: pp-58-2023/5, pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/10, pmk-168-2023/20

## baru-10 (ulangan 2)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/13, uu-7-2021/17, pmk-252-2008/9, pmk-250-2008/1, pmk-252-2008/22
- 2024-07: pp-58-2023/5, pmk-168-2023/25, pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/10

## baru-10 (ulangan 3)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/13, pmk-250-2008/1, pmk-252-2008/9, uu-7-2021/17, pmk-252-2008/10
- 2024-07: pp-58-2023/2, pmk-168-2023/10, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/25
