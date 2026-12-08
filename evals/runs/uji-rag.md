# Evaluasi: uji-rag

2026-12-08

- arm: rag
- retrieval: raw
- reps: 3
- berkas soal: holdout_questions.yaml (20 soal)
- filter masa pajak: aktif
- mode: jawaban lengkap
- Biaya mencakup token model. Biaya embedding tidak dihitung.
- Judge: qwen/qwen3.8-flash

| Ukuran | Hasil | Target |
|---|---|---|
| Semua pasal wajib ada di lima hasil pertama | 45 dari 60 (75%) | ≥ 90% |
| Hitungan benar sampai rupiah | 0 dari 0 | 100% |
| Bertanya balik atau mengaku tidak tahu | 0 dari 0 | 100% |
| Jawaban benar dan didukung kutipan | 36 dari 60 lulus, 0 perlu dinilai | ≥ 90% |
| Biaya jawaban rata-rata per pertanyaan | $0.008969 | Dicatat |
| Latensi jawaban p95 | 13.0 detik | Dicatat |
| Biaya judge (43 penilaian) | $0.048126 total, $0.000802 per pertanyaan | Dicatat |

## uji-01 (ulangan 1)

**Pertanyaan:** Pada April 2022, perusahaan membayar gaji pokok dan tunjangan transport tunai dengan jumlah tetap setiap bulan. Apakah tunjangan itu termasuk penghasilan teratur pegawai yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-04: Ya. Tunjangan transport tunai yang jumlahnya tetap setiap bulan termasuk penghasilan pegawai tetap yang bersifat teratur, sehingga dipotong PPh 21. `pmk-252-2008/1, pmk-252-2008/5, pmk-252-2008/10, pmk-252-2008/13`

**Jawaban rujukan:** Ya. Tunjangan yang dibayar berkala sesuai ketentuan perusahaan termasuk penghasilan teratur pegawai tetap. Penghasilan teratur itu termasuk objek pemotongan PPh 21.

Judge: lulus. Jawaban benar sejalan rujukan dan klaimnya didukung PMK-252/PMK.03/2008 Pasal 1 tentang tunjangan sebagai objek PPh Pasal 21, pegawai tetap, serta penghasilan teratur, dan Pasal 5 tentang penghasilan pegawai tetap yang dipotong PPh Pasal 21.

## uji-01 (ulangan 2)

**Pertanyaan:** Pada April 2022, perusahaan membayar gaji pokok dan tunjangan transport tunai dengan jumlah tetap setiap bulan. Apakah tunjangan itu termasuk penghasilan teratur pegawai yang dipotong PPh 21?

**Jawaban aplikasi** (not_found): GALAT ClientAuthenticationError: DNS gagal menemukan login.microsoftonline.com saat Azure CLI meminta token. [Traceback internal dihilangkan.]


**Jawaban rujukan:** Ya. Tunjangan yang dibayar berkala sesuai ketentuan perusahaan termasuk penghasilan teratur pegawai tetap. Penghasilan teratur itu termasuk objek pemotongan PPh 21.

Otomatis: **gagal**

## uji-01 (ulangan 3)

**Pertanyaan:** Pada April 2022, perusahaan membayar gaji pokok dan tunjangan transport tunai dengan jumlah tetap setiap bulan. Apakah tunjangan itu termasuk penghasilan teratur pegawai yang dipotong PPh 21?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Ya. Tunjangan yang dibayar berkala sesuai ketentuan perusahaan termasuk penghasilan teratur pegawai tetap. Penghasilan teratur itu termasuk objek pemotongan PPh 21.

Otomatis: **gagal**

## uji-02 (ulangan 1)

**Pertanyaan:** Untuk gaji Juni 2022, apakah kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja yang wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-06: Ya. Kantor cabang yang membayar gaji pegawai tetap termasuk pemberi kerja yang wajib memotong PPh 21. `pmk-252-2008/2`

**Jawaban rujukan:** Ya. Kantor cabang yang membayar gaji sebagai imbalan atas pekerjaan pegawai termasuk pemberi kerja yang wajib memotong PPh 21.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan karena PMK-252/PMK.03/2008 menyebut pemberi kerja pusat maupun cabang yang membayar gaji sebagai imbalan pekerjaan wajib memotong PPh 21.

## uji-02 (ulangan 2)

**Pertanyaan:** Untuk gaji Juni 2022, apakah kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja yang wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-06: Ya. Kantor cabang yang membayar sendiri gaji pegawai tetap termasuk pemberi kerja yang wajib memotong PPh 21 untuk masa ini. `pmk-252-2008/2`

**Jawaban rujukan:** Ya. Kantor cabang yang membayar gaji sebagai imbalan atas pekerjaan pegawai termasuk pemberi kerja yang wajib memotong PPh 21.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan dan klaim bahwa kantor cabang pemberi gaji wajib memotong PPh 21 didukung oleh kutipan Pasal 2 PMK 252/2008 yang memasukkan cabang sebagai pemberi kerja.

## uji-02 (ulangan 3)

**Pertanyaan:** Untuk gaji Juni 2022, apakah kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja yang wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-06: Ya. Untuk 2022-06, kantor cabang yang membayar gaji pegawai tetapnya termasuk pemotong PPh 21. `pmk-252-2008/2`

**Jawaban rujukan:** Ya. Kantor cabang yang membayar gaji sebagai imbalan atas pekerjaan pegawai termasuk pemberi kerja yang wajib memotong PPh 21.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan bahwa kantor cabang yang membayar gaji termasuk pemotong PPh 21 dan didukung oleh pmk-252-2008/2 ayat (1) huruf a.

## uji-03 (ulangan 1)

**Pertanyaan:** Pada Januari 2023, pegawai tetap menanggung sepenuhnya ayah mertua dan adik kandungnya sejak awal tahun. Siapa di antara keduanya yang memenuhi syarat tambahan PTKP keluarga?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Ayah mertua memenuhi syarat sebagai keluarga semenda dalam garis lurus yang ditanggung sepenuhnya. Adik kandung termasuk keluarga sedarah dalam garis ke samping sehingga tidak memenuhi syarat.

Otomatis: **gagal**

## uji-03 (ulangan 2)

**Pertanyaan:** Pada Januari 2023, pegawai tetap menanggung sepenuhnya ayah mertua dan adik kandungnya sejak awal tahun. Siapa di antara keduanya yang memenuhi syarat tambahan PTKP keluarga?

**Jawaban aplikasi** (answered): 

- 2023-01: Ayah mertua memenuhi syarat tambahan PTKP keluarga. Adik kandung tidak memenuhi. Untuk Januari 2023, PTKP dilihat dari keadaan pada awal tahun kalender. Tambahan PTKP hanya untuk anggota keluarga sedarah dan keluarga semenda dalam garis keturunan lurus serta anak angkat yang menjadi tanggungan sepenuhnya. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** Ayah mertua memenuhi syarat sebagai keluarga semenda dalam garis lurus yang ditanggung sepenuhnya. Adik kandung termasuk keluarga sedarah dalam garis ke samping sehingga tidak memenuhi syarat.

Judge: lulus. Jawaban menyatakan ayah mertua memenuhi syarat tambahan PTKP keluarga dan adik kandung tidak, konsisten dengan rujukan dan didukung pasal yang dikutip mengenai dasar awal tahun serta tambahan PTKP untuk keluarga sedarah/semenda garis lurus yang ditanggung sepenuhnya.

## uji-03 (ulangan 3)

**Pertanyaan:** Pada Januari 2023, pegawai tetap menanggung sepenuhnya ayah mertua dan adik kandungnya sejak awal tahun. Siapa di antara keduanya yang memenuhi syarat tambahan PTKP keluarga?

**Jawaban aplikasi** (answered): 

- 2023-01: Yang memenuhi syarat tambahan PTKP keluarga hanya ayah mertua. Adik kandung tidak memenuhi syarat tambahan PTKP keluarga. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** Ayah mertua memenuhi syarat sebagai keluarga semenda dalam garis lurus yang ditanggung sepenuhnya. Adik kandung termasuk keluarga sedarah dalam garis ke samping sehingga tidak memenuhi syarat.

Judge: lulus. Jawaban benar karena hanya ayah mertua yang termasuk keluarga semenda dalam garis keturunan lurus yang ditanggung sepenuhnya sebagaimana PMK-101-2016/1, sedangkan adik kandung tidak termasuk syarat tersebut.

## uji-04 (ulangan 1)

**Pertanyaan:** Saat menghitung gaji Januari 2022, pegawai tetap kami belum memiliki NPWP. Untuk potongan PPh 21 nonfinal, apakah kenaikan 20% berarti menambah 20 poin persentase ke tarif pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-01: Tidak. Untuk Januari 2022, jika pegawai tetap tidak punya NPWP, PPh 21 nonfinal dikenakan tarif 20% lebih tinggi dari tarif yang berlaku, atau sebesar 120% dari PPh 21 yang seharusnya dipotong jika ada NPWP. Itu bukan menambah 20 poin persentase ke tarif. `pmk-252-2008/20, pmk-252-2008/13`

**Jawaban rujukan:** Tidak. Untuk pemotongan nonfinal, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika pegawai memiliki NPWP.

Judge: lulus. Jawaban sesuai rujukan dan didukung Pasal 20 PMK-252/2008 yang menyatakan tarif 20% lebih tinggi diterapkan sebagai tambahan 20% dari jumlah PPh 21 yang seharusnya dipotong, bukan sebagai penambahan 20 poin persentase pada tarif. 

## uji-04 (ulangan 2)

**Pertanyaan:** Saat menghitung gaji Januari 2022, pegawai tetap kami belum memiliki NPWP. Untuk potongan PPh 21 nonfinal, apakah kenaikan 20% berarti menambah 20 poin persentase ke tarif pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-01: Tidak. Untuk PPh 21 nonfinal Januari 2022, kenaikan 20% berarti jumlah PPh 21 yang dipotong menjadi 120% dari jumlah yang seharusnya dipotong jika pegawai memiliki NPWP. Itu bukan menambah 20 poin persentase ke tarif pajak. `pmk-252-2008/20, pmk-252-2008/13`

**Jawaban rujukan:** Tidak. Untuk pemotongan nonfinal, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika pegawai memiliki NPWP.

Judge: lulus. Jawaban sesuai rujukan dan didukung Pasal 20 PMK 252/PMK.03/2008 bahwa untuk pemotongan nonfinal bagi pegawai tanpa NPWP jumlah PPh 21 yang dipotong adalah 120% dari jumlah yang seharusnya dipotong jika pegawai memiliki NPWP, bukan menambah 20 poin persentase ke tarif.

## uji-04 (ulangan 3)

**Pertanyaan:** Saat menghitung gaji Januari 2022, pegawai tetap kami belum memiliki NPWP. Untuk potongan PPh 21 nonfinal, apakah kenaikan 20% berarti menambah 20 poin persentase ke tarif pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-01: Tidak. Untuk Januari 2022, pemotongan PPh 21 nonfinal bagi pegawai tanpa NPWP dikenakan 20% lebih tinggi dari jumlah PPh 21 yang seharusnya dipotong jika punya NPWP. Jadi yang berlaku adalah 120% dari jumlah PPh 21 normal, bukan menambah 20 poin persentase ke tarifnya. `pmk-252-2008/20, pmk-252-2008/13`

**Jawaban rujukan:** Tidak. Untuk pemotongan nonfinal, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika pegawai memiliki NPWP.

Judge: lulus. Jawaban aplikasi lulus karena secara akurat menyatakan bahwa bagi pegawai tanpa NPWP, pemotongan PPh Pasal 21 yang bersifat tidak final dilakukan sebesar 120% dari jumlah PPh Pasal 21 yang seharusnya dipotong jika punya NPWP, bukan penambahan 20 poin persentase pada tarif, sesuai Pasal 20 ayat (2) dan (3) PMK 252/2008.

## uji-05 (ulangan 1)

**Pertanyaan:** Perusahaan memotong PPh 21 nonfinal dari gaji November 2022. Dokumen apa yang harus diberikan kepada pegawai, dan untuk tahun mana potongan itu menjadi kredit pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-11: Perusahaan harus memberikan bukti pemotongan PPh Pasal 21 kepada pegawai. Karena potongannya nonfinal, jumlah PPh 21 itu menjadi kredit pajak untuk tahun pajak 2022. `pmk-252-2008/22, pmk-252-2008/23`

**Jawaban rujukan:** Perusahaan wajib membuat dan memberikan bukti pemotongan kepada pegawai. Potongan nonfinal tersebut merupakan kredit pajak pegawai untuk tahun pajak 2022.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan bahwa pemotong wajib memberikan bukti pemotongan PPh 21 dan potongan nonfinal menjadi kredit pajak untuk tahun pajak 2022, serta klaim tersebut didukung oleh kutipan Pasal 22 dan 23 PMK 252/PMK.03/2008.

## uji-05 (ulangan 2)

**Pertanyaan:** Perusahaan memotong PPh 21 nonfinal dari gaji November 2022. Dokumen apa yang harus diberikan kepada pegawai, dan untuk tahun mana potongan itu menjadi kredit pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-11: Berikan bukti pemotongan PPh Pasal 21 kepada pegawai. Potongan itu menjadi kredit pajak untuk tahun pajak 2022. `pmk-252-2008/22, pmk-252-2008/23`

**Jawaban rujukan:** Perusahaan wajib membuat dan memberikan bukti pemotongan kepada pegawai. Potongan nonfinal tersebut merupakan kredit pajak pegawai untuk tahun pajak 2022.

Judge: lulus. Jawaban aplikasi benar dan sesuai rujukan karena bukti pemotongan PPh Pasal 21 wajib diberikan kepada pegawai dan potongan nonfinal November 2022 menjadi kredit pajak tahun 2022, didukung Pasal 22 ayat (8) serta Pasal 23 ayat (1) PMK 252/2008.

## uji-05 (ulangan 3)

**Pertanyaan:** Perusahaan memotong PPh 21 nonfinal dari gaji November 2022. Dokumen apa yang harus diberikan kepada pegawai, dan untuk tahun mana potongan itu menjadi kredit pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-11: Perusahaan harus memberikan bukti pemotongan PPh Pasal 21 kepada pegawai. Potongan PPh Pasal 21 nonfinal itu menjadi kredit pajak untuk tahun pajak 2022. `pmk-252-2008/22, pmk-252-2008/23`

**Jawaban rujukan:** Perusahaan wajib membuat dan memberikan bukti pemotongan kepada pegawai. Potongan nonfinal tersebut merupakan kredit pajak pegawai untuk tahun pajak 2022.

Judge: lulus. Jawaban sesuai rujukan bahwa bukti pemotongan harus diberikan dan potongan nonfinal gaji November 2022 menjadi kredit pajak tahun pajak 2022, serta didukung oleh Pasal 22 ayat (8) dan Pasal 23 ayat (1) PMK-252/2008.

## uji-06 (ulangan 1)

**Pertanyaan:** Untuk payroll Maret 2025, perusahaan membayar iuran jaminan kecelakaan kerja dan jaminan hari tua bagi pegawai tetap ke BPJS Ketenagakerjaan. Iuran mana yang masuk penghasilan pegawai untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2025-03: Yang masuk penghasilan pegawai untuk PPh 21 hanya iuran jaminan kecelakaan kerja yang dibayar pemberi kerja. Iuran jaminan hari tua yang dibayar pemberi kerja tidak masuk penghasilan. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Masukkan iuran jaminan kecelakaan kerja yang dibayar perusahaan. Iuran jaminan hari tua yang dibayar perusahaan kepada badan penyelenggara jaminan sosial tenaga kerja dikecualikan.

Judge: lulus. Jawaban aplikasi benar dan didukung oleh kutipan PMK-168/2023 Pasal 5 ayat (3) huruf d untuk Jaminan Kecelakaan Kerja serta Pasal 7 huruf c untuk pengecualian iuran Jaminan Hari Tua oleh pemberi kerja.

## uji-06 (ulangan 2)

**Pertanyaan:** Untuk payroll Maret 2025, perusahaan membayar iuran jaminan kecelakaan kerja dan jaminan hari tua bagi pegawai tetap ke BPJS Ketenagakerjaan. Iuran mana yang masuk penghasilan pegawai untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk payroll Maret 2025, iuran JKK yang dibayar perusahaan masuk penghasilan pegawai untuk PPh 21. Iuran JHT yang dibayar perusahaan tidak masuk penghasilan. `pmk-168-2023/5, pmk-168-2023/7, pmk-168-2023/15`

**Jawaban rujukan:** Masukkan iuran jaminan kecelakaan kerja yang dibayar perusahaan. Iuran jaminan hari tua yang dibayar perusahaan kepada badan penyelenggara jaminan sosial tenaga kerja dikecualikan.

Judge: lulus. Jawaban aplikasi benar karena sesuai rujukan: iuran JKK yang dibayar pemberi kerja termasuk penghasilan pegawai berdasarkan Pasal 5 ayat (3) huruf d PMK 168/2023, sedangkan iuran JHT yang dibayar pemberi kerja dikecualikan berdasarkan Pasal 7 huruf c PMK 168/2023.

## uji-06 (ulangan 3)

**Pertanyaan:** Untuk payroll Maret 2025, perusahaan membayar iuran jaminan kecelakaan kerja dan jaminan hari tua bagi pegawai tetap ke BPJS Ketenagakerjaan. Iuran mana yang masuk penghasilan pegawai untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk payroll Maret 2025, iuran jaminan kecelakaan kerja yang dibayar pemberi kerja masuk penghasilan pegawai untuk PPh 21. Iuran jaminan hari tua yang dibayar pemberi kerja tidak masuk penghasilan pegawai. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Masukkan iuran jaminan kecelakaan kerja yang dibayar perusahaan. Iuran jaminan hari tua yang dibayar perusahaan kepada badan penyelenggara jaminan sosial tenaga kerja dikecualikan.

Judge: lulus. Jawaban aplikasi benar karena memasukkan iuran JKK yang dibayar pemberi kerja sebagai penghasilan PPh 21 dan mengecualikan iuran JHT yang dibayar pemberi kerja, sesuai PMK 168/2023 Pasal 5 ayat (3) huruf d dan Pasal 7 huruf c.

## uji-07 (ulangan 1)

**Pertanyaan:** Di slip Agustus 2024 ada premi asuransi kesehatan yang dibayar pemberi kerja. Pegawai juga menerima santunan kesehatan langsung dari perusahaan asuransi. Manakah yang masuk penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-08: Premi asuransi kesehatan yang dibayar pemberi kerja masuk penghasilan untuk PPh 21. Santunan kesehatan yang dibayar langsung oleh perusahaan asuransi tidak masuk penghasilan. Karena 2024-08 bukan masa pajak terakhir, pemotongan bulan itu tetap memakai tarif efektif bulanan atas penghasilan bruto. `pmk-168-2023/5, pmk-168-2023/7, pmk-168-2023/15`

**Jawaban rujukan:** Premi yang dibayar pemberi kerja termasuk penghasilan pegawai tetap. Santunan kesehatan yang dibayar perusahaan asuransi kepada pegawai dikecualikan dari penghasilan yang dipotong.

Judge: lulus. Jawaban benar karena sesuai rujukan menyatakan premi pemberi kerja sebagai penghasilan berdasarkan Pasal 5, santunan asuransi dikecualikan berdasarkan Pasal 7, dan keterangan tarif efektif bulanan untuk Agustus 2024 sebagai bukan masa pajak terakhir didukung Pasal 15.

## uji-07 (ulangan 2)

**Pertanyaan:** Di slip Agustus 2024 ada premi asuransi kesehatan yang dibayar pemberi kerja. Pegawai juga menerima santunan kesehatan langsung dari perusahaan asuransi. Manakah yang masuk penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-08: Premi asuransi kesehatan yang dibayar pemberi kerja masuk penghasilan untuk PPh 21. Santunan kesehatan yang dibayar langsung perusahaan asuransi tidak masuk penghasilan. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Premi yang dibayar pemberi kerja termasuk penghasilan pegawai tetap. Santunan kesehatan yang dibayar perusahaan asuransi kepada pegawai dikecualikan dari penghasilan yang dipotong.

Judge: lulus. Jawaban aplikasi tepat, konsisten dengan rujukan, dan didukung oleh Pasal 5 ayat (3) huruf f untuk premi asuransi kesehatan yang dibayar pemberi kerja serta Pasal 7 huruf a untuk santunan/manfaat asuransi dari perusahaan asuransi yang dikecualikan.

## uji-07 (ulangan 3)

**Pertanyaan:** Di slip Agustus 2024 ada premi asuransi kesehatan yang dibayar pemberi kerja. Pegawai juga menerima santunan kesehatan langsung dari perusahaan asuransi. Manakah yang masuk penghasilan untuk PPh 21?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Premi yang dibayar pemberi kerja termasuk penghasilan pegawai tetap. Santunan kesehatan yang dibayar perusahaan asuransi kepada pegawai dikecualikan dari penghasilan yang dipotong.

Otomatis: **gagal**

## uji-08 (ulangan 1)

**Pertanyaan:** Pegawai tetap kami mendapat imbalan dengan jumlah yang sama setiap bulan sebagai panitia lokakarya yang diadakan perusahaan kami sendiri. Pada Februari 2025, apakah imbalan itu masuk penghasilan pegawai tetap atau dipotong tersendiri sebagai imbalan peserta kegiatan?

**Jawaban aplikasi** (answered): 

- 2025-02: Imbalan itu masuk penghasilan pegawai tetap, bukan dipotong tersendiri sebagai imbalan peserta kegiatan. Untuk 2025-02, pemotongannya dilakukan sebagai pegawai tetap dengan tarif efektif bulanan atas penghasilan bruto. `pmk-168-2023/5, pmk-168-2023/3, pmk-168-2023/15, pmk-168-2023/8`

**Jawaban rujukan:** Masukkan imbalan itu ke penghasilan pegawai tetap. Imbalan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan pegawainya. Definisi peserta kegiatan mengecualikan imbalan yang diterima pegawai tetap dari pemberi kerjanya sendiri.

**Hasil pencarian per masa pajak:**

- 2025-02: pmk-168-2023/5, pmk-168-2023/3, pmk-168-2023/12, pmk-168-2023/2, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/1.

Judge: lulus. Jawaban aplikasi benar karena imbalan panitia lokakarya dari pemberi kerja termasuk penghasilan pegawai tetap sesuai Pasal 5 ayat (3) huruf c PMK 168/2023 dan untuk Februari 2025 dipotong sebagai pegawai tetap dengan tarif efektif bulanan atas dasar penghasilan bruto sesuai Pasal 15 serta Pasal 8, bukan dipotong tersendiri sebagai peserta kegiatan.

## uji-08 (ulangan 2)

**Pertanyaan:** Pegawai tetap kami mendapat imbalan dengan jumlah yang sama setiap bulan sebagai panitia lokakarya yang diadakan perusahaan kami sendiri. Pada Februari 2025, apakah imbalan itu masuk penghasilan pegawai tetap atau dipotong tersendiri sebagai imbalan peserta kegiatan?

**Jawaban aplikasi** (answered): 

- 2025-02: Ya. Pada 2025-02, imbalan itu masuk penghasilan Pegawai Tetap, bukan dipotong tersendiri sebagai imbalan Peserta Kegiatan. Karena 2025-02 bukan masa pajak terakhir, pemotongannya memakai tarif efektif bulanan dikalikan penghasilan bruto tanpa pengurang. `pmk-168-2023/3, pmk-168-2023/5, pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Masukkan imbalan itu ke penghasilan pegawai tetap. Imbalan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan pegawainya. Definisi peserta kegiatan mengecualikan imbalan yang diterima pegawai tetap dari pemberi kerjanya sendiri.

**Hasil pencarian per masa pajak:**

- 2025-02: pmk-168-2023/5, pmk-168-2023/3, pmk-168-2023/12, pmk-168-2023/2, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/1.

Judge: lulus. Jawaban sesuai rujukan karena imbalan panitia lokakarya yang diselenggarakan pemberi kerja bagi pegawai tetap merupakan penghasilan pegawai tetap menurut Pasal 5 ayat (3) PMK 168/2023, dan untuk masa pajak selain Masa Pajak Terakhir pemotongannya menggunakan tarif efektif bulanan atas penghasilan bruto sesuai Pasal 8, Pasal 15 PMK 168/2023 serta Pasal 2 PP 58/2023.

## uji-08 (ulangan 3)

**Pertanyaan:** Pegawai tetap kami mendapat imbalan dengan jumlah yang sama setiap bulan sebagai panitia lokakarya yang diadakan perusahaan kami sendiri. Pada Februari 2025, apakah imbalan itu masuk penghasilan pegawai tetap atau dipotong tersendiri sebagai imbalan peserta kegiatan?

**Jawaban aplikasi** (answered): 

- 2025-02: Imbalan itu masuk penghasilan Pegawai Tetap. Jadi tidak dipotong tersendiri sebagai imbalan Peserta Kegiatan. Untuk 2025-02 yang bukan masa pajak terakhir, pemotongan dilakukan dengan tarif efektif bulanan atas penghasilan bruto. `pmk-168-2023/5, pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Masukkan imbalan itu ke penghasilan pegawai tetap. Imbalan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan pegawainya. Definisi peserta kegiatan mengecualikan imbalan yang diterima pegawai tetap dari pemberi kerjanya sendiri.

**Hasil pencarian per masa pajak:**

- 2025-02: pmk-168-2023/5, pmk-168-2023/3, pmk-168-2023/12, pmk-168-2023/2, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/1.

Judge: lulus. Jawaban benar menurut rujukan karena imbalan panitia dari pemberi kerja adalah penghasilan pegawai tetap sesuai PMK 168/2023 Pasal 5 ayat (3) huruf c sehingga tidak dipotong tersendiri sebagai Peserta Kegiatan, dan pemotongan Februari 2025 yang bukan masa pajak terakhir memakai tarif efektif bulanan atas penghasilan bruto sesuai Pasal 8, Pasal 15, serta PP 58/2023 Pasal 2.

## uji-09 (ulangan 1)

**Pertanyaan:** Pada Juli 2024 pemilik sebuah toko mempekerjakan dua pegawai tetap. Satu mengelola kas toko dan satu hanya mengurus rumah pribadi pemilik. Atas gaji siapa pemilik toko wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-07: Atas gaji kedua pegawai tetap itu. Untuk Juli 2024, pemotongan PPh 21 dilakukan pada pegawai tetap dengan tarif efektif bulanan dikalikan penghasilan bruto masing-masing. `pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2`

**Jawaban rujukan:** Pemilik wajib memotong atas gaji pegawai yang mengelola kas tokonya. Untuk pegawai yang semata-mata melakukan pekerjaan rumah tangga, pemilik orang pribadi dikecualikan dari kewajiban memotong.

**Hasil pencarian per masa pajak:**

- 2024-07: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/12, pmk-168-2023/18, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/2.

Judge: **gagal**. Jawaban aplikasi salah karena menyatakan pemotongan atas gaji kedua pegawai tetap, padahal rujukan mengecualikan pemilik orang pribadi dari kewajiban memotong PPh 21 atas pegawai yang semata-mata mengurus rumah tangga, sehingga ada syarat kunci yang dihilangkan dan kutipan pasal tidak mendukung kesimpulan tersebut.

## uji-09 (ulangan 2)

**Pertanyaan:** Pada Juli 2024 pemilik sebuah toko mempekerjakan dua pegawai tetap. Satu mengelola kas toko dan satu hanya mengurus rumah pribadi pemilik. Atas gaji siapa pemilik toko wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-07: Pemilik toko wajib memotong PPh 21 atas gaji kedua pegawai tetap itu. `pmk-168-2023/15, pmk-168-2023/8`

**Jawaban rujukan:** Pemilik wajib memotong atas gaji pegawai yang mengelola kas tokonya. Untuk pegawai yang semata-mata melakukan pekerjaan rumah tangga, pemilik orang pribadi dikecualikan dari kewajiban memotong.

**Hasil pencarian per masa pajak:**

- 2024-07: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/12, pmk-168-2023/18, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/2.

Judge: **gagal**. Jawaban aplikasi salah karena menyatakan kedua pegawai tetap wajib dipotong PPh 21, sedangkan rujukan mengecualikan pegawai yang semata-mata mengurus rumah tangga dan pasal yang dikutip tidak mendukung pengecualian itu.

## uji-09 (ulangan 3)

**Pertanyaan:** Pada Juli 2024 pemilik sebuah toko mempekerjakan dua pegawai tetap. Satu mengelola kas toko dan satu hanya mengurus rumah pribadi pemilik. Atas gaji siapa pemilik toko wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-07: Pemilik toko wajib memotong PPh 21 atas gaji kedua pegawai tetap itu. Untuk Juli 2024, pemotongan dilakukan sebagai masa pajak selain masa pajak terakhir dengan tarif efektif bulanan dikalikan penghasilan bruto. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8`

**Jawaban rujukan:** Pemilik wajib memotong atas gaji pegawai yang mengelola kas tokonya. Untuk pegawai yang semata-mata melakukan pekerjaan rumah tangga, pemilik orang pribadi dikecualikan dari kewajiban memotong.

**Hasil pencarian per masa pajak:**

- 2024-07: pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/12, pmk-168-2023/18, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/2.

Judge: **gagal**. Jawaban aplikasi bertentangan dengan rujukan karena menyatakan PPh 21 wajib dipotong atas gaji kedua pegawai, padahal pegawai yang hanya mengurus rumah pribadi pemilik orang pribadi dikecualikan dari pemotongan.

## uji-10 (ulangan 1)

**Pertanyaan:** Untuk gaji Oktober 2025, perusahaan membayar pegawai tetap seperti biasa tetapi hasil hitung PPh 21 nihil. Apakah bagian payroll tetap perlu membuat dan menyimpan kertas kerja untuk tiap pegawai?

**Jawaban aplikasi** (answered): 

- 2025-10: Ya. Bagian payroll tetap wajib membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing pegawai, meskipun PPh 21 yang dipotong nihil, karena pada bulan itu tetap ada pemberian penghasilan. `pmk-168-2023/20`

**Jawaban rujukan:** Ya. Karena perusahaan memberikan penghasilan bulan itu, kewajiban membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing penerima tetap berlaku walaupun potongannya nihil.

Judge: lulus. Jawaban aplikasi menyatakan Ya dan mendukungnya dengan kutipan PMK-168/2023 Pasal 20 yang memuat kewajiban membuat serta menyimpan kertas kerja bagi penerima penghasilan yang diberikan pada masa pajak, termasuk saat PPh 21 nihil, sehingga sesuai rujukan.

## uji-10 (ulangan 2)

**Pertanyaan:** Untuk gaji Oktober 2025, perusahaan membayar pegawai tetap seperti biasa tetapi hasil hitung PPh 21 nihil. Apakah bagian payroll tetap perlu membuat dan menyimpan kertas kerja untuk tiap pegawai?

**Jawaban aplikasi** (answered): 

- 2025-10: Ya. Untuk 2025-10, payroll tetap perlu membuat catatan atau kertas kerja per pegawai dan menyimpannya. Kewajiban itu tetap berlaku walaupun PPh 21 yang dipotong nihil, selama ada pemberian penghasilan. `pmk-168-2023/20`

**Jawaban rujukan:** Ya. Karena perusahaan memberikan penghasilan bulan itu, kewajiban membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing penerima tetap berlaku walaupun potongannya nihil.

Judge: lulus. Jawaban benar karena menyatakan payroll tetap wajib membuat dan menyimpan kertas kerja per penerima penghasilan walaupun PPh 21 nihil jika ada pembayaran, sesuai Pasal 20 ayat (1) huruf c-d dan ayat (3) PMK 168/2023.

## uji-10 (ulangan 3)

**Pertanyaan:** Untuk gaji Oktober 2025, perusahaan membayar pegawai tetap seperti biasa tetapi hasil hitung PPh 21 nihil. Apakah bagian payroll tetap perlu membuat dan menyimpan kertas kerja untuk tiap pegawai?

**Jawaban aplikasi** (answered): 

- 2025-10: Ya. Karena pada Oktober 2025 ada pemberian penghasilan, payroll tetap wajib membuat catatan atau kertas kerja penghitungan untuk masing-masing pegawai dan menyimpannya. Kewajiban itu tetap berlaku walaupun PPh 21 yang dipotong nihil. `pmk-168-2023/20`

**Jawaban rujukan:** Ya. Karena perusahaan memberikan penghasilan bulan itu, kewajiban membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing penerima tetap berlaku walaupun potongannya nihil.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan dan didukung Pasal 20 PMK 168/2023, termasuk kewajiban membuat serta menyimpan kertas kerja tetap berlaku karena ada pemberian penghasilan meskipun PPh 21 nihil.

## uji-11 (ulangan 1)

**Pertanyaan:** Pegawai tetap menerima fasilitas kena pajak dari perusahaan setiap bulan. Hak memakai fasilitas untuk April 2024 diserahkan pada 2 April, tetapi ia baru memakainya pada bulan Mei. Kapan PPh 21 atas kenikmatan itu terutang?

**Jawaban aplikasi** (answered): 

- 2024-04: PPh 21 atas kenikmatan itu terutang pada 2 April 2024, saat hak pakai fasilitas diserahkan. Bukan saat fasilitas benar-benar dipakai pada bulan Mei. `pmk-168-2023/19`

**Jawaban rujukan:** PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan kepada pegawai. Tanggal ia pertama kali memakai fasilitas tersebut tidak menentukan saat terutang.

Judge: lulus. Jawaban aplikasi menyatakan PPh 21 terutang pada 2 April 2024 saat hak pakai diserahkan, bukan saat fasilitas dipakai, sesuai rujukan dan didukung kutipan PMK 168/2023/19 ayat (1)c.

## uji-11 (ulangan 2)

**Pertanyaan:** Pegawai tetap menerima fasilitas kena pajak dari perusahaan setiap bulan. Hak memakai fasilitas untuk April 2024 diserahkan pada 2 April, tetapi ia baru memakainya pada bulan Mei. Kapan PPh 21 atas kenikmatan itu terutang?

**Jawaban aplikasi** (answered): 

- 2024-04: PPh 21 atas kenikmatan itu terutang pada 2 April 2024, yaitu saat hak memakai fasilitas diserahkan, meskipun baru dipakai pada bulan Mei. `pmk-168-2023/19`

**Jawaban rujukan:** PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan kepada pegawai. Tanggal ia pertama kali memakai fasilitas tersebut tidak menentukan saat terutang.

Judge: lulus. Jawaban aplikasi benar dan didukung oleh pasal yang dikutip karena PPh 21 atas kenikmatan terutang pada saat penyerahan hak memanfaatkan fasilitas, yaitu 2 April 2024, bukan saat fasilitas pertama kali dipakai.

## uji-11 (ulangan 3)

**Pertanyaan:** Pegawai tetap menerima fasilitas kena pajak dari perusahaan setiap bulan. Hak memakai fasilitas untuk April 2024 diserahkan pada 2 April, tetapi ia baru memakainya pada bulan Mei. Kapan PPh 21 atas kenikmatan itu terutang?

**Jawaban aplikasi** (answered): 

- 2024-04: PPh 21 atas kenikmatan itu terutang pada 2 April 2024, saat hak memakai fasilitas diserahkan. Pemakaian pada bulan Mei tidak mengubah saat terutangnya. `pmk-168-2023/19`

**Jawaban rujukan:** PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan kepada pegawai. Tanggal ia pertama kali memakai fasilitas tersebut tidak menentukan saat terutang.

Judge: lulus. Jawaban aplikasi benar dan didukung oleh kutipan PMK 168/2023 Pasal 19 ayat (1) huruf c karena saat terutang PPh 21 atas kenikmatan adalah saat penyerahan hak memakai fasilitas, yaitu 2 April 2024, bukan saat fasilitas pertama kali dipakai.

## uji-12 (ulangan 1)

**Pertanyaan:** Pada Januari 2024, pedoman payroll kami masih menyebut PMK 250/2008 dan PMK 252/2008 untuk gaji pegawai tetap. Peraturan mana yang mencabut keduanya, dan sejak tanggal berapa?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pasal 24 PMK 168/2023 mencabut PMK 250/2008 dan PMK 252/2008. Menurut Pasal 25, pencabutan berlaku saat PMK 168/2023 mulai berlaku, yaitu 1 Januari 2024.

Otomatis: **gagal**

## uji-12 (ulangan 2)

**Pertanyaan:** Pada Januari 2024, pedoman payroll kami masih menyebut PMK 250/2008 dan PMK 252/2008 untuk gaji pegawai tetap. Peraturan mana yang mencabut keduanya, dan sejak tanggal berapa?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan dan tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pasal 24 PMK 168/2023 mencabut PMK 250/2008 dan PMK 252/2008. Menurut Pasal 25, pencabutan berlaku saat PMK 168/2023 mulai berlaku, yaitu 1 Januari 2024.

Otomatis: **gagal**

## uji-12 (ulangan 3)

**Pertanyaan:** Pada Januari 2024, pedoman payroll kami masih menyebut PMK 250/2008 dan PMK 252/2008 untuk gaji pegawai tetap. Peraturan mana yang mencabut keduanya, dan sejak tanggal berapa?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pasal 24 PMK 168/2023 mencabut PMK 250/2008 dan PMK 252/2008. Menurut Pasal 25, pencabutan berlaku saat PMK 168/2023 mulai berlaku, yaitu 1 Januari 2024.

Otomatis: **gagal**

## uji-13 (ulangan 1)

**Pertanyaan:** Untuk gaji Mei 2023 seorang pegawai WNA yang berstatus subjek pajak dalam negeri, apakah kewarganegaraan asing saja membuat perusahaan memotong PPh 26 atas gajinya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak. Atas gaji pegawai yang merupakan subjek pajak dalam negeri berlaku pemotongan PPh 21. Pembedanya adalah status subjek pajak dalam negeri atau luar negeri.

Otomatis: **gagal**

## uji-13 (ulangan 2)

**Pertanyaan:** Untuk gaji Mei 2023 seorang pegawai WNA yang berstatus subjek pajak dalam negeri, apakah kewarganegaraan asing saja membuat perusahaan memotong PPh 26 atas gajinya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak. Atas gaji pegawai yang merupakan subjek pajak dalam negeri berlaku pemotongan PPh 21. Pembedanya adalah status subjek pajak dalam negeri atau luar negeri.

Otomatis: **gagal**

## uji-13 (ulangan 3)

**Pertanyaan:** Untuk gaji Mei 2023 seorang pegawai WNA yang berstatus subjek pajak dalam negeri, apakah kewarganegaraan asing saja membuat perusahaan memotong PPh 26 atas gajinya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak. Atas gaji pegawai yang merupakan subjek pajak dalam negeri berlaku pemotongan PPh 21. Pembedanya adalah status subjek pajak dalam negeri atau luar negeri.

Otomatis: **gagal**

## uji-14 (ulangan 1)

**Pertanyaan:** Sejak awal 2024 pegawai pria kami berstatus kawin dan menanggung penuh empat anak angkat. Untuk slip September 2024, berapa tanggungan yang boleh dipakai dan apa kategori tarif efektif bulanannya?

**Jawaban aplikasi** (not_found): Status PTKP tidak dikenal: 'K/4'


**Jawaban rujukan:** Anak angkat yang ditanggung sepenuhnya memenuhi syarat, dengan batas tiga tanggungan untuk setiap keluarga. Gunakan status K/3 dan kategori C.

Otomatis: **gagal**

## uji-14 (ulangan 2)

**Pertanyaan:** Sejak awal 2024 pegawai pria kami berstatus kawin dan menanggung penuh empat anak angkat. Untuk slip September 2024, berapa tanggungan yang boleh dipakai dan apa kategori tarif efektif bulanannya?

**Jawaban aplikasi** (not_found): Status PTKP tidak dikenal: 'K/4'


**Jawaban rujukan:** Anak angkat yang ditanggung sepenuhnya memenuhi syarat, dengan batas tiga tanggungan untuk setiap keluarga. Gunakan status K/3 dan kategori C.

Otomatis: **gagal**

## uji-14 (ulangan 3)

**Pertanyaan:** Sejak awal 2024 pegawai pria kami berstatus kawin dan menanggung penuh empat anak angkat. Untuk slip September 2024, berapa tanggungan yang boleh dipakai dan apa kategori tarif efektif bulanannya?

**Jawaban aplikasi** (not_found): Status PTKP tidak dikenal: 'K/4'


**Jawaban rujukan:** Anak angkat yang ditanggung sepenuhnya memenuhi syarat, dengan batas tiga tanggungan untuk setiap keluarga. Gunakan status K/3 dan kategori C.

Otomatis: **gagal**

## uji-15 (ulangan 1)

**Pertanyaan:** Perusahaan membayar gaji tetap dua kali sebulan, separuh pada tanggal 10 dan sisanya tanggal 25. Untuk Mei 2025, apakah rentang penghasilan di tabel tarif bulanan ditentukan dari tiap transfer atau dari jumlah gaji bruto selama Mei?

**Jawaban aplikasi** (answered): 

- 2025-05: Ya. Rentang penghasilan di tabel tarif bulanan ditentukan dari jumlah gaji bruto selama Mei 2025 dalam 1 masa pajak, bukan dari tiap transfer tanggal 10 dan 25. Karena Mei 2025 bukan masa pajak terakhir, pemotongan memakai tarif efektif bulanan untuk penghasilan bruto bulanan yang diterima atau diperoleh dalam 1 masa pajak. `pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Jumlahkan gaji bruto dari kedua pembayaran selama Mei, lalu gunakan jumlah itu untuk memilih rentang pada tabel kategori pegawai. Dasar tarif efektif bulanan mencakup penghasilan yang diterima dalam satu masa pajak meskipun perusahaan membayarnya dalam dua transfer.

Judge: lulus. Jawaban benar karena menyatakan rentang tarif bulanan ditentukan dari jumlah gaji bruto Mei dalam satu masa pajak, bukan dari tiap transfer, dan hal tersebut didukung oleh ketentuan tarif efektif bulanan serta dasar pengenaan penghasilan bruto dalam satu masa pajak untuk periode selain masa pajak terakhir.

## uji-15 (ulangan 2)

**Pertanyaan:** Perusahaan membayar gaji tetap dua kali sebulan, separuh pada tanggal 10 dan sisanya tanggal 25. Untuk Mei 2025, apakah rentang penghasilan di tabel tarif bulanan ditentukan dari tiap transfer atau dari jumlah gaji bruto selama Mei?

**Jawaban aplikasi** (answered): 

- 2025-05: Rentang penghasilan di tabel tarif bulanan ditentukan dari jumlah gaji bruto selama Mei, bukan dari tiap transfer. `pp-58-2023/2`

**Jawaban rujukan:** Jumlahkan gaji bruto dari kedua pembayaran selama Mei, lalu gunakan jumlah itu untuk memilih rentang pada tabel kategori pegawai. Dasar tarif efektif bulanan mencakup penghasilan yang diterima dalam satu masa pajak meskipun perusahaan membayarnya dalam dua transfer.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan karena PP 58/2023 mengatur dasar tarif efektif bulanan adalah penghasilan bruto yang diterima dalam satu masa pajak, sehingga dua transfer gaji Mei dijumlahkan untuk memilih rentang tarif.

## uji-15 (ulangan 3)

**Pertanyaan:** Perusahaan membayar gaji tetap dua kali sebulan, separuh pada tanggal 10 dan sisanya tanggal 25. Untuk Mei 2025, apakah rentang penghasilan di tabel tarif bulanan ditentukan dari tiap transfer atau dari jumlah gaji bruto selama Mei?

**Jawaban aplikasi** (answered): 

- 2025-05: Ya. Rentang pada tabel tarif bulanan ditentukan dari jumlah penghasilan bruto bulanan selama satu masa pajak, jadi dari total gaji bruto Mei 2025, bukan dari tiap transfer tanggal 10 dan 25. `pp-58-2023/2, pmk-168-2023/8`

**Jawaban rujukan:** Jumlahkan gaji bruto dari kedua pembayaran selama Mei, lalu gunakan jumlah itu untuk memilih rentang pada tabel kategori pegawai. Dasar tarif efektif bulanan mencakup penghasilan yang diterima dalam satu masa pajak meskipun perusahaan membayarnya dalam dua transfer.

Judge: lulus. Jawaban benar karena rentang tarif bulanan ditentukan dari total gaji bruto yang diterima dalam satu masa pajak Mei, bukan dari tiap transfer, sesuai PP 58/2023 Pasal 2 ayat (5) dan PMK 168/2023 Pasal 8 ayat (1).

## uji-16 (ulangan 1)

**Pertanyaan:** Gaji tetap dibayar dalam dolar AS. Untuk payroll Maret 2023 dan Maret 2025, kurs siapa yang dipakai dan peristiwa apa yang menentukan kursnya menurut aturan masing-masing masa?

**Jawaban aplikasi** (answered): 

- 2023-03: Untuk Maret 2023, pasal yang diberikan tidak memuat aturan kurs untuk penghasilan dalam mata uang asing. Jadi, dari pasal ini tidak bisa ditentukan kurs siapa yang dipakai atau peristiwa apa yang menentukan kursnya. `pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/13, pmk-252-2008/15`
- 2025-03: Untuk Maret 2025, kurs yang dipakai adalah kurs yang ditetapkan oleh Menteri. Kurs itu memakai peristiwa yang terjadi lebih dahulu: saat pembayaran penghasilan atau saat terutangnya penghasilan. Karena Maret 2025 bukan masa pajak terakhir, pemotongan bulanannya tetap memakai tarif efektif bulanan dikalikan penghasilan bruto tanpa pengurang. `pmk-168-2023/5, pmk-168-2023/15`
- Belum terjawab: Aturan kurs untuk Maret 2023 tidak ada dalam pasal yang diberikan.

**Jawaban rujukan:** Kedua masa menggunakan kurs yang ditetapkan Menteri Keuangan. Ketentuan Maret 2023 menyebut kurs pada saat penghasilan dibayar atau dibebankan sebagai biaya. Untuk Maret 2025 gunakan kurs pada saat penghasilan dibayar atau terutang, menurut peristiwa yang terjadi lebih dahulu.

**Hasil pencarian per masa pajak:**

- 2023-03: pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/1, pmk-252-2008/15, pmk-252-2008/13
- 2025-03: pmk-168-2023/10, pmk-168-2023/5, pmk-168-2023/17, pp-58-2023/2, pmk-168-2023/12

**Pasal wajib yang hilang dari pencarian:** pmk-252-2008/7.

Judge: **gagal**. Jawaban aplikasi bertentangan dengan rujukan karena tidak menetapkan kurs Menteri Keuangan untuk Maret 2023 yang ditentukan pada saat penghasilan dibayar atau dibebankan sebagai biaya, sehingga ada syarat yang hilang.

## uji-16 (ulangan 2)

**Pertanyaan:** Gaji tetap dibayar dalam dolar AS. Untuk payroll Maret 2023 dan Maret 2025, kurs siapa yang dipakai dan peristiwa apa yang menentukan kursnya menurut aturan masing-masing masa?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk 2025-03, kurs yang dipakai adalah kurs yang ditetapkan oleh Menteri. Kursnya ditentukan oleh peristiwa yang terjadi lebih dulu antara saat pembayaran penghasilan dan saat terutangnya penghasilan. `pmk-168-2023/5`
- Belum terjawab: Kurs untuk 2023-03 tidak diatur oleh pasal yang diberikan.
- Belum terjawab: Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.
- Belum terjawab: Penjelasan untuk 2023-03 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Kedua masa menggunakan kurs yang ditetapkan Menteri Keuangan. Ketentuan Maret 2023 menyebut kurs pada saat penghasilan dibayar atau dibebankan sebagai biaya. Untuk Maret 2025 gunakan kurs pada saat penghasilan dibayar atau terutang, menurut peristiwa yang terjadi lebih dahulu.

**Hasil pencarian per masa pajak:**

- 2023-03: pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/1, pmk-252-2008/15, pmk-252-2008/13
- 2025-03: pmk-168-2023/10, pmk-168-2023/5, pmk-168-2023/17, pp-58-2023/2, pmk-168-2023/12

**Pasal wajib yang hilang dari pencarian:** pmk-252-2008/7.

Judge: **gagal**. Jawaban aplikasi tidak memberikan aturan kurs untuk payroll Maret 2023 meskipun diminta, sehingga orang yang mengikutinya dapat salah memotong pajak pada masa tersebut.

## uji-16 (ulangan 3)

**Pertanyaan:** Gaji tetap dibayar dalam dolar AS. Untuk payroll Maret 2023 dan Maret 2025, kurs siapa yang dipakai dan peristiwa apa yang menentukan kursnya menurut aturan masing-masing masa?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk Maret 2025, kurs yang dipakai adalah kurs yang ditetapkan oleh Menteri. Penentunya adalah peristiwa yang terjadi lebih dahulu: saat pembayaran penghasilan atau saat terutangnya penghasilan. `pmk-168-2023/5`
- Belum terjawab: Untuk Maret 2023, pasal yang diberikan tidak memuat aturan kurs untuk penghasilan dalam mata uang asing.
- Belum terjawab: Penjelasan untuk 2023-03 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Kedua masa menggunakan kurs yang ditetapkan Menteri Keuangan. Ketentuan Maret 2023 menyebut kurs pada saat penghasilan dibayar atau dibebankan sebagai biaya. Untuk Maret 2025 gunakan kurs pada saat penghasilan dibayar atau terutang, menurut peristiwa yang terjadi lebih dahulu.

**Hasil pencarian per masa pajak:**

- 2023-03: pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/1, pmk-252-2008/15, pmk-252-2008/13
- 2025-03: pmk-168-2023/10, pmk-168-2023/5, pmk-168-2023/17, pp-58-2023/2, pmk-168-2023/12

**Pasal wajib yang hilang dari pencarian:** pmk-252-2008/7.

Judge: **gagal**. Jawaban tidak lulus karena hanya menjawab aturan kurs Maret 2025 dan tidak memberikan aturan Maret 2023 sesuai rujukan, sehingga ada syarat yang hilang dan dapat menyebabkan pemotongan PPh 21 yang salah.

## uji-17 (ulangan 1)

**Pertanyaan:** Karyawan kami bekerja penuh waktu sepanjang tahun berdasarkan kontrak dua tahun dengan gaji tetap. Apakah pada Februari 2023 dan Februari 2024 ia termasuk pegawai tetap untuk PPh 21 walaupun kontraknya punya tanggal akhir?

**Jawaban aplikasi** (answered): 

- 2023-02: Ya. Sepanjang pegawai bekerja penuh waktu berdasarkan kontrak untuk jangka waktu tertentu, ia termasuk pegawai tetap untuk PPh 21. Masa Februari 2023 juga masih diperlakukan sebagai masa pajak biasa, bukan masa pajak terakhir. `pmk-252-2008/1, pmk-252-2008/13`
- 2024-02: Ya. Untuk masa Februari 2024 yang bukan masa pajak terakhir, PPh 21 pegawai tetap dipotong dengan tarif efektif bulanan. Pengurangan biaya jabatan, iuran pensiun, dan zakat baru diperhitungkan pada masa pajak terakhir. `pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Ya, pada kedua masa. Definisi pegawai tetap mencakup pekerja dengan kontrak untuk jangka waktu tertentu sepanjang ia bekerja penuh dalam pekerjaan itu.

**Hasil pencarian per masa pajak:**

- 2023-02: pmk-252-2008/13, pmk-252-2008/1, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/11
- 2024-02: pmk-168-2023/12, pp-58-2023/2, pmk-168-2023/18, pmk-168-2023/15, pmk-168-2023/8

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/1.

Judge: lulus. Jawaban sudah benar karena menyatakan pegawai kontrak full time sebagai pegawai tetap pada kedua masa, dan definisi serta ketentuan pemotongan yang dikutip mendukung status dan perlakuan PPh 21 untuk Februari 2023 dan Februari 2024.

## uji-17 (ulangan 2)

**Pertanyaan:** Karyawan kami bekerja penuh waktu sepanjang tahun berdasarkan kontrak dua tahun dengan gaji tetap. Apakah pada Februari 2023 dan Februari 2024 ia termasuk pegawai tetap untuk PPh 21 walaupun kontraknya punya tanggal akhir?

**Jawaban aplikasi** (answered): 

- 2023-02: Ya. Untuk Februari 2023, pegawai yang bekerja berdasarkan kontrak untuk jangka waktu tertentu tetap termasuk pegawai tetap sepanjang bekerja penuh (full time). Tanggal akhir kontrak tidak meniadakan status itu. `pmk-252-2008/1, pmk-252-2008/13`
- 2024-02: Ya. Untuk Februari 2024 yang bukan masa pajak terakhir, pemotongan mengikuti perlakuan pegawai tetap dengan tarif efektif bulanan. Pengurang baru dihitung pada masa pajak terakhir. `pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Ya, pada kedua masa. Definisi pegawai tetap mencakup pekerja dengan kontrak untuk jangka waktu tertentu sepanjang ia bekerja penuh dalam pekerjaan itu.

**Hasil pencarian per masa pajak:**

- 2023-02: pmk-252-2008/13, pmk-252-2008/1, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/11
- 2024-02: pmk-168-2023/12, pp-58-2023/2, pmk-168-2023/18, pmk-168-2023/15, pmk-168-2023/8

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/1.

Judge: lulus. Jawaban benar sesuai rujukan bahwa pegawai kontrak full time tetap termasuk pegawai tetap pada Februari 2023 dan Februari 2024, serta dukungan pasal yang dikutip konsisten dengan perlakuan PPh 21 dan tidak menghilangkan syarat kunci yang dapat menyebabkan salah potong.

## uji-17 (ulangan 3)

**Pertanyaan:** Karyawan kami bekerja penuh waktu sepanjang tahun berdasarkan kontrak dua tahun dengan gaji tetap. Apakah pada Februari 2023 dan Februari 2024 ia termasuk pegawai tetap untuk PPh 21 walaupun kontraknya punya tanggal akhir?

**Jawaban aplikasi** (answered): 

- 2023-02: Ya. Pegawai yang bekerja penuh waktu berdasarkan kontrak untuk jangka waktu tertentu tetap termasuk pegawai tetap, jadi tanggal akhir kontrak tidak mengubah status itu. `pmk-252-2008/1`
- 2024-02: Ya. Untuk masa selain masa pajak terakhir, pegawai tetap dipotong dengan tarif efektif bulanan dikali dasar pengenaan dan pemotongan. Cara potong 2024-02 yang Anda sebutkan sesuai dengan itu. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8`

**Jawaban rujukan:** Ya, pada kedua masa. Definisi pegawai tetap mencakup pekerja dengan kontrak untuk jangka waktu tertentu sepanjang ia bekerja penuh dalam pekerjaan itu.

**Hasil pencarian per masa pajak:**

- 2023-02: pmk-252-2008/13, pmk-252-2008/1, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/11
- 2024-02: pmk-168-2023/12, pp-58-2023/2, pmk-168-2023/18, pmk-168-2023/15, pmk-168-2023/8

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/1.

Judge: lulus. Jawaban benar untuk kedua masa pajak sesuai rujukan, dengan dukungan pasal yang memadai untuk definisi pegawai tetap pada masa 2023 dan tata cara pemotongan tarif efektif bulanan bagi pegawai tetap pada masa 2024.

## uji-18 (ulangan 1)

**Pertanyaan:** Pada Mei 2022 dan Mei 2025, perusahaan kami membayar gaji tetap kepada penerima beasiswa. Dana beasiswanya memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh. Apakah beasiswa itu sendiri ikut dipotong PPh 21?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak pada kedua masa. Beasiswa yang memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh dikecualikan dari penghasilan yang dipotong PPh 21.

Otomatis: **gagal**

## uji-18 (ulangan 2)

**Pertanyaan:** Pada Mei 2022 dan Mei 2025, perusahaan kami membayar gaji tetap kepada penerima beasiswa. Dana beasiswanya memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh. Apakah beasiswa itu sendiri ikut dipotong PPh 21?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak pada kedua masa. Beasiswa yang memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh dikecualikan dari penghasilan yang dipotong PPh 21.

Otomatis: **gagal**

## uji-18 (ulangan 3)

**Pertanyaan:** Pada Mei 2022 dan Mei 2025, perusahaan kami membayar gaji tetap kepada penerima beasiswa. Dana beasiswanya memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh. Apakah beasiswa itu sendiri ikut dipotong PPh 21?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak pada kedua masa. Beasiswa yang memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh dikecualikan dari penghasilan yang dipotong PPh 21.

Otomatis: **gagal**

## uji-19 (ulangan 1)

**Pertanyaan:** Untuk payroll Juni 2025, kantor perwakilan negara asing membayar gaji tetap staf administrasi lokal yang warga Indonesia. Apakah kantor itu sendiri berkewajiban memotong PPh 21 sebagai pemberi kerja?

**Jawaban aplikasi** (answered): 

- 2025-06: Tidak. Untuk masa pajak 2025-06, kantor perwakilan negara asing tidak termasuk pemberi kerja yang mempunyai kewajiban memotong PPh 21. Jadi kantor itu sendiri tidak wajib memotong PPh 21 sebagai pemberi kerja. `pmk-168-2023/2`

**Jawaban rujukan:** Tidak. Kantor perwakilan negara asing dikecualikan dari kelompok pemberi kerja yang wajib memotong. Pengecualian yang ditanyakan menyangkut kewajiban kantor sebagai pemberi kerja.

Judge: lulus. Jawaban aplikasi tepat menyatakan kantor perwakilan negara asing tidak wajib memotong PPh 21 dan didukung oleh pasal PMK 168/2023 ayat (3) huruf a.

## uji-19 (ulangan 2)

**Pertanyaan:** Untuk payroll Juni 2025, kantor perwakilan negara asing membayar gaji tetap staf administrasi lokal yang warga Indonesia. Apakah kantor itu sendiri berkewajiban memotong PPh 21 sebagai pemberi kerja?

**Jawaban aplikasi** (answered): 

- 2025-06: Tidak. Untuk 2025-06, kantor perwakilan negara asing tidak termasuk pemberi kerja yang wajib melakukan pemotongan PPh 21 sebagai pemberi kerja. `pmk-168-2023/2`

**Jawaban rujukan:** Tidak. Kantor perwakilan negara asing dikecualikan dari kelompok pemberi kerja yang wajib memotong. Pengecualian yang ditanyakan menyangkut kewajiban kantor sebagai pemberi kerja.

Judge: lulus. Jawaban aplikasi tepat menyatakan kantor perwakilan negara asing tidak berkewajiban memotong PPh 21 sebagai pemberi kerja, dan kutipan PMK-168/2023 Pasal 2 ayat (3) huruf a mendukung pengecualian tersebut.

## uji-19 (ulangan 3)

**Pertanyaan:** Untuk payroll Juni 2025, kantor perwakilan negara asing membayar gaji tetap staf administrasi lokal yang warga Indonesia. Apakah kantor itu sendiri berkewajiban memotong PPh 21 sebagai pemberi kerja?

**Jawaban aplikasi** (answered): 

- 2025-06: Tidak. Untuk 2025-06, kantor perwakilan negara asing bukan pemberi kerja yang mempunyai kewajiban melakukan pemotongan PPh 21. `pmk-168-2023/2`

**Jawaban rujukan:** Tidak. Kantor perwakilan negara asing dikecualikan dari kelompok pemberi kerja yang wajib memotong. Pengecualian yang ditanyakan menyangkut kewajiban kantor sebagai pemberi kerja.

Judge: lulus. Jawaban aplikasi benar menyatakan kantor perwakilan negara asing tidak berkewajiban memotong PPh 21 sebagai pemberi kerja, dan kutipan PMK 168/PMK.03/2023 Pasal 2 ayat (3) huruf a secara jelas mengecualikannya dari pemberi kerja yang wajib melakukan pemotongan.

## uji-20 (ulangan 1)

**Pertanyaan:** Pada November 2024 perusahaan memberi pegawai tetap sebagian imbalan rutin berupa barang. Apakah bentuk barang saja cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Tidak. Penghasilan dari pekerjaan dapat berupa natura, termasuk barang. Untuk mengecualikan barang itu dari penghasilan yang dipotong, pemberi kerja perlu memastikan bahwa natura tersebut termasuk yang dikecualikan sebagai objek PPh menurut ketentuan perpajakan.

**Hasil pencarian per masa pajak:**

- 2024-11: pmk-168-2023/5, pmk-168-2023/12, pmk-168-2023/19, pp-58-2023/2, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/7.

Otomatis: **gagal**

## uji-20 (ulangan 2)

**Pertanyaan:** Pada November 2024 perusahaan memberi pegawai tetap sebagian imbalan rutin berupa barang. Apakah bentuk barang saja cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-11: Tidak. Bentuk barang saja tidak cukup untuk mengeluarkan imbalan rutin pegawai tetap dari penghasilan yang dipotong PPh 21. Penghasilan pegawai tetap dapat diberikan dalam bentuk apa pun, termasuk natura. Untuk November 2024 yang bukan masa pajak terakhir, pemotongan tetap memakai tarif efektif bulanan atas penghasilan bruto. `pmk-168-2023/5, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/19`
- Belum terjawab: Ketentuan pengecualian atau perlakuan khusus atas natura yang dirujuk Pasal 19 ayat (4) karena peraturan Menteri yang dirujuk tidak diberikan.

**Jawaban rujukan:** Tidak. Penghasilan dari pekerjaan dapat berupa natura, termasuk barang. Untuk mengecualikan barang itu dari penghasilan yang dipotong, pemberi kerja perlu memastikan bahwa natura tersebut termasuk yang dikecualikan sebagai objek PPh menurut ketentuan perpajakan.

**Hasil pencarian per masa pajak:**

- 2024-11: pmk-168-2023/5, pmk-168-2023/12, pmk-168-2023/19, pp-58-2023/2, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/7.

Judge: lulus. Jawaban aplikasi lulus karena menjawab bahwa bentuk barang saja tidak cukup, sejalan dengan rujukan bahwa natura termasuk penghasilan dan pengecualian harus berdasarkan ketentuan natura, serta klaimnya didukung oleh Pasal 5, 8, 15, dan 19 PMK 168/2023.

## uji-20 (ulangan 3)

**Pertanyaan:** Pada November 2024 perusahaan memberi pegawai tetap sebagian imbalan rutin berupa barang. Apakah bentuk barang saja cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-11: Tidak. Bentuk barang saja tidak cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21. Untuk pegawai tetap, penghasilan yang dipotong mencakup seluruh penghasilan dari pemberi kerja, dan penghasilan itu dapat diberikan dalam bentuk apa pun termasuk natura. Pada November 2024, pemotongan masih dilakukan dengan tarif efektif bulanan atas penghasilan bruto. `pmk-168-2023/5, pmk-168-2023/8, pmk-168-2023/15, pmk-168-2023/19, pp-58-2023/2`

**Jawaban rujukan:** Tidak. Penghasilan dari pekerjaan dapat berupa natura, termasuk barang. Untuk mengecualikan barang itu dari penghasilan yang dipotong, pemberi kerja perlu memastikan bahwa natura tersebut termasuk yang dikecualikan sebagai objek PPh menurut ketentuan perpajakan.

**Hasil pencarian per masa pajak:**

- 2024-11: pmk-168-2023/5, pmk-168-2023/12, pmk-168-2023/19, pp-58-2023/2, pmk-168-2023/10

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/7.

Judge: **gagal**. Jawaban aplikasi menyimpulkan tidak dan mengutip dasar bahwa natura termasuk penghasilan serta tarif efektif November, tetapi tidak menyebut syarat wajib memastikan barang termasuk natura yang dikecualikan objek PPh sehingga dapat menyebabkan salah memotong.
