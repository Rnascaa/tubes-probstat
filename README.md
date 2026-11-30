# Tugas Besar Probabilitas dan Statistika

Repositori ini berisi sumber LaTeX dan PDF laporan tugas besar mata kuliah Probabilitas dan Statistika, kelas RC, Semester Ganjil 2026/2027, Program Studi Teknik Informatika, Fakultas Teknologi Industri, Institut Teknologi Sumatera.

Dosen pengampu: Imam Eko Wicaksono, S.Si., M.Si.

## Judul penelitian

**Analisis Pengaruh Durasi Bermain Game terhadap Waktu Belajar Mandiri serta Perbandingan Variansi Waktu Belajar Mahasiswa Berdasarkan Durasi Bermain Game**

Penelitian ini mengkaji hubungan durasi bermain game dengan waktu belajar mandiri mahasiswa, sekaligus membandingkan variasi waktu belajar antara dua kelompok berdasarkan durasi bermain game.

| Variabel | Definisi operasional | Satuan |
| --- | --- | --- |
| X: durasi bermain game | Total waktu bermain game digital melalui ponsel, komputer, atau konsol selama tujuh hari terakhir, dibagi tujuh. Hari tanpa bermain tetap dihitung. | Jam/hari |
| Y: waktu belajar mandiri | Total waktu belajar di luar perkuliahan terjadwal selama tujuh hari terakhir, dibagi tujuh. Meliputi membaca materi, mengulang pelajaran, mengerjakan tugas, dan latihan soal. Waktu yang bersamaan dengan bermain game tidak dihitung sebagai waktu belajar. | Jam/hari |

Istilah *pengaruh* dalam judul dianalisis sebagai hubungan statistik melalui regresi linier sederhana. Data survei observasional tidak cukup untuk menyimpulkan hubungan sebab akibat.

## Anggota kelompok

| No. | Nama | NIM |
| --- | --- | --- |
| 1 | Falih Aufa Salim | 125140012 |
| 2 | Zhico Apta Pradita | 125140030 |
| 3 | Pangestu Anton Widodo | 125140069 |
| 4 | Seysar Rizky Sujadi | 125140148 |
| 5 | Vito Ariyanta Lukmana | 125140211 |

## Status pengerjaan

Repositori saat ini memuat kerangka laporan, definisi variabel, metode analisis, rumus, serta [PDF laporan](main.pdf). Tabel data mentah, nilai hasil perhitungan, grafik, dokumentasi survei, dan sebagian interpretasi masih berupa placeholder yang perlu dilengkapi dari data nyata.

Contoh kode Python tersedia di lampiran dalam `isi.tex`. Berkas data `data_tubes.csv` yang dirujuk contoh tersebut dan skrip Python terpisah belum tersedia di repositori.

## Alur pengerjaan tugas

Tahapan berikut mengikuti [spesifikasi tugas besar](docs/spek-tugas.pdf) dan kerangka dalam `isi.tex`.

1. Menetapkan populasi, sampel, dan instrumen survei. Rancangan laporan menyasar mahasiswa aktif ITERA angkatan 2024 sampai 2026 melalui kuesioner daring. Definisi populasi dan sampel perlu dipastikan terlebih dahulu dengan dosen pengampu.
2. Mengumpulkan sedikitnya 50 pasangan data numerik X dan Y dari responden nyata. Mencatat sumber, prosedur pengumpulan, dan bukti survei, lalu menyusun tabel data mentah dengan satu baris per responden.
3. Memeriksa kelengkapan dan konsistensi satuan data. Menghitung minimum, maksimum, rentang, rata-rata, variansi sampel, dan standar deviasi, kemudian membuat histogram X dan Y.
4. Menaksir rata-rata dan variansi populasi pada tingkat kepercayaan 90% dan 95%. Menyertakan langkah perhitungan, galat estimasi, serta visualisasi distribusi normal dan chi-square yang diminta dalam spesifikasi.
5. Menguji hipotesis rata-rata satu arah dan dua arah pada tingkat kepercayaan 90%, 95%, dan 99%. Menentukan nilai acuan rata-rata beserta alasannya, hipotesis nol dan alternatif, statistik uji, daerah kritis, keputusan, dan interpretasi.
6. Membagi responden menjadi dua kelompok yang tidak beririsan berdasarkan X, dengan batas yang logis dan dijelaskan. Contoh dalam kerangka memakai X kurang dari atau sama dengan median dan X lebih dari median. Membandingkan variansi Y pada kedua kelompok menggunakan distribusi F dengan titik kritis f(0,05) dan f(0,01).
7. Membentuk model regresi linier sederhana `Y_hat = a + bX`, menghitung korelasi Pearson dan koefisien determinasi, lalu menguji signifikansi koefisien regresi melalui uji-t pada tingkat kepercayaan 95%. Menyertakan scatter plot, garis regresi, serta contoh prediksi interpolasi dan ekstrapolasi.
8. Menghubungkan hasil deskriptif, penaksiran, uji hipotesis, uji variansi, dan regresi dalam satu pembahasan. Menulis kesimpulan yang menjawab rumusan masalah, memeriksa perhitungan dengan contoh manual, dan mengganti seluruh placeholder sebelum menyusun keluaran akhir.

## Susunan laporan

| Bagian | Isi |
| --- | --- |
| Bagian awal | Sampul, kata pengantar, daftar isi, daftar tabel, dan daftar gambar. |
| Bab I: Pendahuluan | Latar belakang, rumusan masalah, dan tujuan penelitian. |
| Bab II: Metodologi | Definisi variabel, populasi dan sampel, prosedur pengumpulan data, serta metode analisis. |
| Bab III: Hasil dan Pembahasan | Statistik deskriptif dan penaksiran parameter, uji hipotesis, pembagian kelompok, uji F, regresi linier sederhana, dan analisis hasil terintegrasi. |
| Bab IV: Kesimpulan | Jawaban atas rumusan masalah dan saran berdasarkan hasil penelitian. |
| Daftar pustaka | Referensi yang digunakan dalam laporan. |
| Lampiran | Data mentah, kode analisis, uraian perhitungan manual, serta dokumentasi dan bukti pengumpulan data. |

## Struktur berkas

| Berkas atau folder | Fungsi |
| --- | --- |
| [main.tex](main.tex) | Dokumen utama yang menyatukan seluruh bagian laporan. |
| [identitas.tex](identitas.tex) | Judul, identitas mata kuliah, anggota kelompok, dosen, dan nama variabel. |
| [cover.tex](cover.tex) | Tata letak sampul laporan. |
| [kata_pengantar.tex](kata_pengantar.tex) | Teks kata pengantar. |
| [isi.tex](isi.tex) | Isi Bab I sampai Bab IV, daftar pustaka, dan lampiran. |
| [config.sty](config.sty) | Pengaturan font, margin, spasi, judul, daftar isi, sitasi, dan format halaman. |
| [referensi.bib](referensi.bib) | Basis data referensi untuk daftar pustaka. |
| [gambar/](gambar/) | Aset gambar laporan; saat ini berisi logo ITERA. |
| [docs/spek-tugas.pdf](docs/spek-tugas.pdf) | Ketentuan dan spesifikasi tugas besar. |
| [main.pdf](main.pdf) | PDF hasil kompilasi laporan yang tersimpan di repositori. |
| `.gitignore` | Mengecualikan folder `tmp/` dan berkas bantu kompilasi dari Git. |
| `.gitattributes` | Menandai PDF dan PNG sebagai berkas biner. |

Untuk memperbarui isi penelitian, sunting `isi.tex`; untuk memperbarui judul atau identitas kelompok, sunting `identitas.tex`. Tambahkan aset grafik ke `gambar/` dan sumber pustaka ke `referensi.bib`, lalu kompilasi melalui `main.tex`.

## Kompilasi laporan

Gunakan distribusi LaTeX seperti MiKTeX atau TeX Live yang menyediakan XeLaTeX dan Biber. Font Times New Roman harus tersedia karena digunakan oleh `config.sty` melalui paket `fontspec`.

Jalankan perintah berikut secara berurutan dari folder repositori:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
biber main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Hasilnya adalah `main.pdf`. Pemanggilan ulang XeLaTeX memperbarui sitasi, daftar isi, dan referensi silang setelah Biber memproses daftar pustaka.

## Keluaran pengumpulan

Menurut spesifikasi, tugas dikumpulkan paling lambat **11 Desember 2026 pukul 23.59 WIB** dalam arsip `Tugas-Besar-Probstat-[Kelas - Kelompok].zip`, berisi:

- `Laporan-Tubes-Probstat-[Kelas - Kelompok].pdf`: laporan lengkap setelah data dan analisis selesai.
- `Slide-Probstat-[Kelas - Kelompok].pdf`: slide untuk presentasi sekitar 10 menit.

Sesuaikan bagian `[Kelas - Kelompok]` dengan kelas RC dan identitas kelompok saat pengumpulan. Slide presentasi dan arsip pengumpulan belum tersedia di repositori.
