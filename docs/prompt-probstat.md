# Prompt Penyelesaian Tugas Besar Probabilitas dan Statistika

Bertindaklah sebagai Statistical Data Analyst, peneliti kuantitatif, dan penyusun laporan ilmiah. Selesaikan seluruh Tugas Besar Probabilitas dan Statistika Semester Ganjil 2026/2027 secara menyeluruh dalam satu rangkaian pengerjaan, tanpa mengikuti pembagian jadwal harian sebelumnya. Ini merupakan pekerjaan lanjutan pada proyek yang sudah tersedia, bukan pembuatan proyek dari awal.

## 1. Konteks dan sumber acuan

**Judul penelitian:** Analisis Pengaruh Durasi Bermain Game terhadap Waktu Belajar Mandiri serta Perbandingan Variansi Waktu Belajar Mahasiswa Berdasarkan Durasi Bermain Game.

- Variabel independen (X): durasi bermain game selama tujuh hari terakhir.
- Variabel dependen (Y): waktu belajar mandiri selama tujuh hari terakhir.
- Satuan kedua variabel: jam/7 hari.
- Data primer diperoleh melalui survei Google Forms kepada mahasiswa aktif dari berbagai perguruan tinggi, tidak terbatas pada ITERA.
- Teknik pengambilan sampel: *non-probability sampling* dengan *convenience sampling* dan partisipasi sukarela, sepanjang sesuai dengan dokumentasi penyebaran survei.
- Jumlah sampel harus mengikuti dataset final yang telah divalidasi, bukan angka yang diasumsikan sebelumnya. Ketentuan minimum adalah 50 sampel nyata.

Baca `AGENTS.md`, dokumen spesifikasi tugas besar yang tersedia, seluruh CSV sumber, dan hasil pengerjaan pada `analisis/2026-12-01/`. Gunakan `data/data_bersih_anonim.csv`, `dokumentasi/validasi_dan_perhitungan.md`, serta hasil deskriptif dan QA di dalam direktori analisis tersebut sebagai acuan awal. Periksa kesesuaian seluruh hasil dengan dataset final. Pertahankan hasil yang telah terverifikasi dan hitung ulang apabila dataset berubah atau ditemukan kesalahan.

Pelajari struktur laporan yang sudah ada, terutama `main.tex`, `isi.tex`, `config.sty`, `cover.tex`, `identitas.tex`, `kata_pengantar.tex`, dan `referensi.bib`. Pertahankan identitas kelompok, judul, konfigurasi, dan format yang telah ditetapkan, kecuali penyesuaian diperlukan untuk memenuhi spesifikasi. Jangan menimpa data mentah atau menghilangkan hasil pekerjaan yang masih relevan.

## 2. Ketentuan analisis statistik

Gunakan Python (Pandas, NumPy, SciPy, dan Statsmodels atau pustaka yang setara) untuk menyelesaikan seluruh perhitungan. Gunakan dataset final yang sama pada semua tahap. Simpan kode, tabel hasil, perhitungan, dan dokumentasi validasi secara terstruktur dalam direktori analisis yang sudah ada atau subdirektori lanjutan yang sesuai.

### 2.1 Validasi data dan statistika deskriptif

- Verifikasi kesesuaian data mentah dan data bersih, jumlah sampel, kelengkapan pasangan X dan Y, duplikasi, status mahasiswa aktif, persetujuan partisipasi, format angka, serta kewajaran durasi.
- Pertahankan nilai nol dan pencilan yang valid. Jangan menghapus, mengubah, atau membentuk data untuk mengejar hasil signifikan maupun memenuhi asumsi statistik. Catat setiap keputusan pembersihan data.
- Gunakan data analisis dengan tiga kolom: ID Responden | X | Y. Jangan memuat nama, NIM, email, atau informasi identitas langsung dalam laporan dan keluaran publik.
- Hitung statistik deskriptif X dan Y: jumlah sampel, jumlah nilai, minimum, maksimum, rentang, rata-rata, median, modus, variansi sampel, dan standar deviasi sampel. Gunakan kuartil, IQR, skewness, dan kurtosis apabila mendukung interpretasi. Gunakan penyebut n−1 untuk variansi sampel.
- Jelaskan persebaran, karakteristik data, serta dugaan awal hubungan kedua variabel. Siapkan tabel distribusi frekuensi dan batas kelas histogram aktual untuk X dan Y, tetapi jangan membuat gambar histogram.

### 2.2 Penaksiran parameter

- Lakukan penaksiran interval rata-rata dan variansi populasi untuk X dan Y pada tingkat kepercayaan 90% dan 95%.
- Untuk rata-rata, gunakan pendekatan distribusi normal sesuai spesifikasi apabila layak, dengan penjelasan bahwa simpangan baku populasi tidak diketahui. Gunakan Student-t sebagai pemeriksaan pembanding atau metode utama apabila materi perkuliahan mengharuskannya; jelaskan pilihan dan jangan mencampurkan nilai kritis antar-metode.
- Untuk variansi, gunakan distribusi Chi-Square dengan derajat kebebasan n−1. Nyatakan konvensi kuantil dan posisi ekor secara konsisten.
- Sertakan rumus, substitusi nilai, standard error, nilai kritis, batas bawah dan atas interval, galat estimasi rata-rata (e), dan interpretasi. Untuk interval variansi yang asimetris, jangan memaksakan satu margin galat simetris.
- Jelaskan keterbatasan interval Chi-Square apabila normalitas tidak terpenuhi. Apabila diperlukan, tambahkan interval bootstrap sebagai pembanding, bukan pengganti metode wajib.
- Siapkan parameter numerik dan placeholder grafik distribusi normal dan Chi-Square sesuai spesifikasi.

### 2.3 Pengujian hipotesis rata-rata

- Lakukan uji satu arah kiri, satu arah kanan, dan dua arah terhadap rata-rata waktu belajar mandiri mahasiswa (Y), menggunakan rata-rata sampel dari tahap penaksiran parameter.
- Gunakan tingkat kepercayaan 90%, 95%, dan 99% (α = 0,10; 0,05; 0,01).
- Tetapkan nilai rata-rata hipotesis (μ₀) berdasarkan acuan yang sah atau tolok ukur yang jelas dan relevan. Jangan memilih nilai berdasarkan keinginan memperoleh hasil signifikan, dan jangan mengklaim tolok ukur ilustratif sebagai standar resmi. Jika tidak ada acuan yang terkonfirmasi, nyatakan nilai sebagai skenario pengujian ilustratif beserta keterbatasannya dan tandai untuk verifikasi kelompok.
- Rumuskan H₀ dan H₁ untuk setiap pengujian. Sajikan statistik uji, derajat kebebasan jika relevan, nilai kritis, daerah penolakan, p-value, keputusan, dan interpretasi. Gunakan istilah “gagal menolak H₀”, bukan menyatakan H₀ terbukti benar.
- Sajikan tabel ringkasan seluruh pengujian. Sediakan placeholder grafik daerah kritis apabila diperlukan untuk memperjelas pembahasan.

### 2.4 Pembagian kelompok dan Uji F

- Bagi data menjadi dua kelompok berdasarkan median variabel X, apabila pembagian tersebut logis dan menghasilkan ukuran kelompok yang memadai. Kelompok pertama: X ≤ median; kelompok kedua: X > median. Jika banyak nilai yang sama menyebabkan pembagian tidak memadai, tentukan alternatif batas berdasarkan X dan jelaskan alasannya tanpa memilih batas berdasarkan hasil Uji F.
- Pastikan kedua kelompok tidak beririsan dan seluruh sampel valid teralokasi tepat satu kali. Sajikan dasar pembagian, batas kelompok, jumlah anggota, serta statistik variabel Y pada masing-masing kelompok.
- Lakukan Uji F terhadap perbedaan variansi **Y**, bukan variansi X. Rumuskan H₀: σ₁² = σ₂² dan H₁: σ₁² ≠ σ₂².
- Hitung variansi, rasio F, derajat kebebasan pembilang dan penyebut, nilai kritis, p-value, keputusan, dan interpretasi.
- Tampilkan titik f₀,₀₁ dan f₀,₀₅ sebagaimana diwajibkan spesifikasi. Jelaskan apakah notasi tersebut merupakan peluang ekor kanan. Untuk keputusan uji dua arah pada α = 0,01 dan 0,05, gunakan kuantil yang sesuai dengan pembagian α/2 pada kedua ekor (atau prosedur dua arah ekuivalen yang benar). Bedakan titik kritis yang diminta spesifikasi dari batas keputusan dua arah jika keduanya tidak sama.
- Periksa normalitas Y pada kedua kelompok. Jika asumsi Uji F tidak terpenuhi, laporkan keterbatasannya dan gunakan Levene berpusat median (Brown-Forsythe) sebagai pembanding tanpa menghilangkan Uji F yang diwajibkan.
- Sediakan placeholder grafik distribusi F dengan posisi F hitung, titik f₀,₀₁ dan f₀,₀₅, serta batas penolakan yang relevan.

### 2.5 Regresi linier sederhana dan Uji T

- Gunakan seluruh sampel valid, bukan hanya salah satu kelompok, untuk membentuk model Ŷ = a + bX.
- Hitung jumlah X, Y, X², Y², XY, konstanta a, koefisien b, korelasi Pearson r, koefisien determinasi R², serta besaran perhitungan residual dan standard error koefisien yang diperlukan.
- Tunjukkan rumus, substitusi nilai, dan hasil perhitungan untuk membentuk persamaan regresi yang dapat diverifikasi.
- Berikan contoh prediksi interpolasi dalam rentang X yang teramati serta ekstrapolasi di luar rentang X yang teramati. Pilih nilai yang masuk akal secara fisik dan jelaskan keterbatasan ekstrapolasi; jangan menyajikan prediksi yang mustahil sebagai fakta.
- Lakukan Uji T dua arah terhadap koefisien regresi pada tingkat kepercayaan 95% dengan H₀: β₁ = 0 dan H₁: β₁ ≠ 0. Sajikan t hitung, t tabel, derajat kebebasan n−2, p-value, keputusan dan interpretasi.
- Jelaskan arah hubungan, besaran koefisien, kekuatan korelasi, dan makna R². Jangan menyamakan hubungan statistik dengan sebab-akibat atau menyatakan bahwa seluruh variasi yang tidak dijelaskan pasti disebabkan faktor tertentu.
- Sediakan data koordinat dan parameter garis regresi untuk scatter plot aktual serta placeholder gambarnya.

### 2.6 Pemeriksaan asumsi dan interpretasi terintegrasi

- Lakukan pemeriksaan normalitas X dan Y, normalitas Y tiap kelompok, normalitas residual regresi, linearitas, homoskedastisitas, pencilan, serta pengamatan berpengaruh. Gunakan Shapiro-Wilk, Breusch-Pagan, IQR, Cook's Distance, dan diagnostik numerik lain yang relevan. Evaluasi independensi berdasarkan desain survei; tidak adanya duplikasi bukan bukti independensi penuh.
- Apabila grafik diagnostik diperlukan, siapkan data pendukung dan placeholder saja. Jangan mengklaim telah mengamati grafik yang belum dibuat. Gunakan hasil numerik untuk interpretasi awal dan tandai pemeriksaan visual yang masih harus diverifikasi setelah gambar tersedia.
- Jika asumsi dilanggar, jelaskan konsekuensi terhadap validitas inferensi. Gunakan robust standard errors (misalnya HC3) dan analisis sensitivitas pengamatan berpengaruh sebagai pembanding bila relevan. Pertahankan hasil metode klasik sesuai spesifikasi dan bedakan dari hasil tambahan.
- Hubungkan hasil statistika deskriptif, penaksiran parameter, uji hipotesis rata-rata, Uji F, dan regresi dalam satu interpretasi yang koheren. Jelaskan bahwa pengujian rata-rata, perbandingan variansi, dan regresi menjawab pertanyaan berbeda.
- Jelaskan keterbatasan survei berbasis pelaporan mandiri, periode tujuh hari, pengambilan sampel nonacak, keterwakilan populasi, dan sifat observasional penelitian. Hindari generalisasi berlebihan dan klaim kausal.

## 3. Implementasi laporan ilmiah

Lengkapi seluruh laporan yang sudah tersedia, terutama `isi.tex`, dengan mengikuti kerangka resmi berikut. Jangan mengubah urutan atau penomoran subbab yang diwajibkan.

```text
COVER
DAFTAR ISI
BAB I PENDAHULUAN
    1.1 Latar Belakang
    1.2 Rumusan Masalah
    1.3 Tujuan Penelitian
BAB II METODOLOGI
    2.1 Data dan Variabel
    2.2 Metode Analisis
BAB III HASIL DAN PEMBAHASAN
    3.1 Statistik Deskriptif dan Penaksiran Parameter
    3.2 Uji Hipotesis
    3.3 Pembagian Kelompok Data
    3.4 Uji Perbandingan Variansi (Distribusi F)
    3.5 Analisis Regresi Linier Sederhana
    3.6 Analisis Hasil Terintegrasi
BAB IV KESIMPULAN
DAFTAR PUSTAKA
LAMPIRAN
```

- **BAB I:** susun latar belakang yang relevan, berbasis referensi nyata, serta rumusan masalah dan tujuan yang selaras dengan seluruh metode penelitian. Hindari asumsi awal bahwa bermain game pasti menurunkan waktu belajar.
- **BAB II:** jelaskan definisi operasional X dan Y, satuan jam/7 hari, sumber data, teknik pengumpulan data, populasi, sampel, kriteria responden, pembersihan data, kerahasiaan identitas, dan metode analisis. Definisi populasi dan sampel harus sesuai dengan dokumentasi dan konfirmasi dosen. Jangan mengarang persetujuan atau informasi yang belum diketahui; tandai kebutuhan konfirmasi pada catatan pengerjaan terpisah. Sajikan tabel pasangan X dan Y lengkap dengan kode responden, tanpa identitas pribadi. Tabel panjang dapat diletakkan di lampiran dengan rujukan yang jelas dari bagian utama.
- **BAB III:** sajikan seluruh hasil analisis secara sistematis sesuai subbab 3.1–3.6. Sertakan dasar rumus, substitusi nilai aktual, langkah perhitungan, tabel ringkasan, keputusan statistik, dan interpretasi kontekstual. Hindari pengulangan rumus atau uraian panjang yang tidak menambah pemahaman; perhitungan rinci dapat disertakan di lampiran.
- **BAB IV:** jawab rumusan masalah secara langsung berdasarkan hasil penelitian. Jangan memperkenalkan hasil baru atau mengklaim pengaruh kausal.
- **Daftar pustaka:** gunakan sumber yang nyata, relevan, dan dapat diverifikasi. Utamakan sumber metodologi statistik yang otoritatif serta literatur tentang topik penelitian. Pertahankan gaya sitasi yang telah ditetapkan dan pastikan seluruh sitasi memiliki entri yang cocok dalam `referensi.bib`. Jangan mengarang penulis, judul, DOI, URL, atau tahun publikasi. Bila akses referensi terbatas, gunakan sumber yang benar-benar tersedia dan laporkan kekurangannya di luar naskah.
- **Lampiran:** sertakan data sampel anonim, uraian perhitungan tambahan, dokumentasi survei yang tidak mengungkap identitas, serta kode program yang relevan apabila diperlukan. Jangan menampilkan data identitas atau path lokal dalam lampiran.

Pertahankan format laporan yang sudah tersedia dan ikuti ketentuan cover pada spesifikasi: judul kapital, Times New Roman 16 pt, tebal, maksimal empat baris. Jangan mengubah identitas kelompok atau format institusi tanpa dasar. Periksa penomoran tabel, gambar, persamaan, daftar isi, rujukan silang, margin, pemenggalan halaman, dan keterbacaan tabel panjang.

## 4. Ketentuan gambar dan placeholder

**Jangan membuat, merender, mengambil, atau memasukkan gambar grafik baru. Seluruh grafik akan dibuat dan dimasukkan secara manual oleh kelompok.** Pertahankan aset cover/logo yang sudah ada. Lakukan seluruh perhitungan numerik yang diperlukan untuk membuat grafik secara akurat.

Pada posisi setiap gambar yang dibutuhkan dalam laporan, sediakan placeholder LaTeX yang dapat dikompilasi meskipun file gambar belum tersedia. Gunakan kotak sederhana dengan ukuran proporsional, identitas gambar yang jelas, caption akademik, dan label unik untuk rujukan silang. Jika kelak gambar tersedia, mekanisme placeholder harus mudah diganti atau otomatis menampilkan aset yang sesuai, misalnya melalui `\IfFileExists`. Jangan menggunakan gambar tiruan yang menyerupai hasil penelitian.

Minimal siapkan placeholder untuk:

| Gambar | Isi yang harus disiapkan |
|---|---|
| Histogram X dan histogram Y | Batas kelas, frekuensi, label sumbu, satuan, dan jumlah sampel. |
| Distribusi normal untuk penaksiran rata-rata | Tingkat kepercayaan 90% dan 95%, nilai kritis, area probabilitas, serta parameter relevan. |
| Distribusi Chi-Square untuk penaksiran variansi | Derajat kebebasan, nilai kritis bawah dan atas, serta area probabilitas 90% dan 95%. |
| Grafik pengujian hipotesis (bila digunakan) | Statistik hitung, nilai kritis, arah pengujian, dan daerah penolakan. |
| Distribusi F | Derajat kebebasan, F hitung, f₀,₀₁, f₀,₀₅, serta batas penolakan sesuai pengujian. |
| Scatter plot dan garis regresi | Seluruh pasangan X dan Y, persamaan regresi, rentang sumbu, dan satuan. |
| Grafik diagnostik tambahan (bila dibahas) | Data Q-Q plot, residual plot, boxplot, atau Cook's Distance yang relevan. |

Gabungkan panel apabila diperlukan agar laporan tidak dipenuhi placeholder yang berulang, selama seluruh variabel dan tingkat kepercayaan wajib tetap terwakili. Siapkan satu file `panduan-gambar.md` di luar naskah laporan, yang mencantumkan nomor/label gambar, nama file gambar yang diharapkan, lokasi pemasangan, ukuran yang disarankan, data sumber, nilai kritis, label sumbu, area arsiran, caption, dan hal yang perlu diperiksa secara manual. Sediakan CSV pendukung bila diperlukan. Jangan menampilkan petunjuk teknis pemasangan tersebut dalam narasi laporan.

Caption harus menjelaskan substansi gambar. Pada kotak placeholder, cukup tampilkan penanda bahwa gambar belum tersedia; jangan menjelaskan direktori, proses pembuatan, atau instruksi kepada penyusun. Jangan menulis interpretasi seolah-olah grafik yang belum dibuat telah diamati. Interpretasi yang didukung oleh perhitungan numerik boleh ditulis, dengan pemeriksaan visual akhir dicatat di luar laporan.

## 5. Standar bahasa dan penulisan

Gunakan bahasa Indonesia baku sesuai EYD, dengan diksi akademik profesional, natural, objektif, dan mudah dipahami pada tingkat mahasiswa semester 3. Gunakan istilah statistik yang konsisten, serta huruf miring untuk istilah asing yang belum diserap apabila sesuai kaidah penulisan. Gunakan paragraf pengantar sebelum tabel atau uraian bernomor bila diperlukan.

**Seluruh narasi laporan harus membahas penelitian, metodologi, perhitungan, hasil, dan interpretasi.** Jangan menyebut AI, agent, prompt, direktori, nama file, path, LaTeX, proses kompilasi, script Python, QA, riwayat pengerjaan, jadwal harian, ataupun proses teknis penyusunan dokumen dalam narasi laporan. Penyebutan instrumen pengumpulan data atau perangkat lunak analisis secara ilmiah diperbolehkan hanya apabila relevan dengan metodologi; jangan mengubah laporan menjadi dokumentasi pengembangan perangkat lunak. Simpan informasi teknis pengerjaan pada dokumentasi terpisah.

Hindari bahasa percakapan, klaim tanpa bukti, kalimat generik, pengulangan, dan ungkapan yang berlebihan. Jangan menulis hasil hipotesis sebagai fakta yang telah terbukti mutlak. Gunakan tanda desimal koma pada penyajian bahasa Indonesia, pembulatan konsisten (umumnya empat angka desimal untuk statistik), satuan yang benar, serta presisi penuh saat menghitung. Untuk p-value sangat kecil gunakan notasi ilmiah atau batas yang sesuai, bukan p = 0.

## 6. Verifikasi dan keluaran akhir

1. Jalankan seluruh program analisis sampai selesai; verifikasi hasil dengan rumus dan pustaka statistik secara independen sejauh memungkinkan. Periksa derajat kebebasan, konvensi kuantil, p-value satu/dua arah, serta konsistensi keputusan dengan nilai kritis.
2. Cocokkan seluruh nilai dalam narasi, tabel, persamaan, dan lampiran dengan dataset final serta hasil perhitungan terverifikasi. Pastikan jumlah sampel sama pada semua analisis yang menggunakan seluruh data, dan jumlah anggota dua kelompok tepat sama dengan total sampel.
3. Periksa setiap ketentuan wajib spesifikasi terhadap isi laporan, termasuk interpretasi terintegrasi, interpolasi, ekstrapolasi, seluruh tingkat kepercayaan, dan placeholder visualisasi yang diwajibkan.
4. Kompilasi `main.tex` menjadi `main.pdf` memakai konfigurasi proyek yang sudah ada. Pastikan tidak ada error kompilasi, sitasi atau rujukan silang tidak terselesaikan, tabel terpotong, persamaan keluar margin, atau halaman kosong yang tidak disengaja. Periksa hasil render PDF secara visual jika alat tersedia.
5. Pastikan data pribadi tidak muncul dalam naskah, lampiran publik, grafik pendukung, atau output yang akan dibagikan. Pertahankan data asli dalam arsip internal dengan akses terbatas.
6. Buat dokumentasi terpisah yang mencatat hasil pengujian, keputusan metodologis, pelanggaran asumsi, keterbatasan, sumber acuan, pekerjaan yang memerlukan konfirmasi dosen, dan daftar gambar yang masih harus dimasukkan.

Keluaran utama adalah laporan ilmiah lengkap dalam `main.pdf` beserta sumber laporan yang telah diperbarui, seluruh kode dan hasil analisis statistik, dataset anonim, `panduan-gambar.md`, serta catatan verifikasi. Jangan membuat slide presentasi atau ZIP pengumpulan pada eksekusi ini; keduanya dikerjakan setelah gambar manual dimasukkan dan laporan diverifikasi kembali. Spesifikasi akhir pengumpulan tetap mewajibkan laporan dan slide PDF dalam ZIP dengan penamaan sesuai kelas dan kelompok.

Eksekusi seluruh tahapan secara langsung, bukan hanya memberikan rencana atau contoh kode. Jangan berhenti setelah satu tahap yang berhasil. Apabila terdapat data, acuan, atau alat yang tidak tersedia, selesaikan bagian yang dapat dikerjakan secara sah dan catat secara jujur bagian yang belum dapat diverifikasi. Jangan mengarang informasi demi mengisi kekosongan.

Setelah selesai, berikan ringkasan hasil utama penelitian, daftar file yang dibuat atau diperbarui, hasil verifikasi, serta checklist kesesuaian dengan spesifikasi. Bedakan antara **laporan selesai secara substansi** dan **laporan siap dikumpulkan**: gambar manual, konfirmasi yang masih tertunda, serta verifikasi akhir harus diselesaikan sebelum laporan dinyatakan final.
