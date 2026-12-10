# Final Compliance Matrix — Phase 7

Audit akhir mengacu pada `docs/spek-tugas.pdf` dan dilakukan pada 9 Desember 2026.

| Kelompok persyaratan | Ketentuan | Status | Bukti utama |
|---|---|---:|---|
| Umum | Laporan ilmiah berkelompok, maksimum 5 anggota | LULUS | `dist/Laporan-Tubes-Probstat-RC - 3.pdf`, sampul; `identitas.tex` |
| Umum | Minimal 50 sampel nyata dan dua variabel numerik terkait | LULUS | 108 pasangan pada `analisis/2026-12-01/data/data_bersih_anonim.csv`; Lampiran 1 |
| Data | Definisi populasi, sampel, variabel, satuan, sumber, dan teknik sampling | LULUS | Bab II; `analisis/2026-12-01/dokumentasi/validasi_dan_perhitungan.md` |
| Data | Tabel data lengkap dan histogram | LULUS | Bab III dan Lampiran 1; `gambar/figure/histogram_xy.pdf` |
| Deskriptif | Minimum, maksimum, mean, variansi, simpangan baku, dan interpretasi | LULUS | Bab III §3.1 |
| Penaksiran | Selang mean dan variansi pada 90% serta 95%, galat, rumus, dan visualisasi | LULUS | Bab III §3.1; `selang_normal.pdf`, `selang_chi_kuadrat.pdf` |
| Uji hipotesis | Uji satu arah kiri/kanan dan dua arah pada 90%, 95%, 99% | LULUS | Bab III §3.2; `uji_rata_rata.pdf`; tolok ukur μ₀=14 jam/7 hari |
| Uji F | Kelompok berdasarkan X, variansi yang diuji adalah Y, kelompok tidak beririsan | LULUS | Bab III §3.3–3.4; n₁=59, n₂=49; `anggota_kelompok.csv` |
| Uji F | Rasio F, titik kritis 0,05 dan 0,01, grafik, keputusan, interpretasi | LULUS | Bab III §3.4; `distribusi_f.pdf`; Brown–Forsythe sebagai pembanding |
| Regresi | Model Ŷ=a+bX, a dan b, korelasi, R², scatter plot, garis regresi | LULUS | Bab III §3.5; `regresi_xy.pdf` |
| Regresi | Prediksi interpolasi dan ekstrapolasi | LULUS | Bab III §3.5; X=14 dan X=90 |
| Regresi | Uji-t kemiringan pada kepercayaan 95% dan interpretasi | LULUS | Bab III §3.5; `diagnostik_regresi.pdf` |
| Integrasi | Interpretasi terintegrasi dan keterbatasan kausalitas/generaliasi | LULUS | Bab III §3.6 dan Bab IV |
| Struktur | Sampul, daftar isi, Bab I–IV, daftar pustaka, dan lampiran | MENUNGGU KOMPILASI | Source `isi.tex` sudah memuat Lampiran 1–5; jumlah halaman final diverifikasi setelah `main.pdf` dikompilasi ulang |
| Lampiran | Data sampel, dokumentasi survei, kode Python, dan uraian perhitungan manual | LULUS (SOURCE) | Lampiran 1–4 tersedia; Lampiran 5 ditulis dalam LaTeX dengan substitusi numerik untuk setiap tahap analisis dan dicocokkan dengan `inferensi.json` |
| Spreadsheet | Formula aktif, evaluasi LibreOffice, tanpa error formula | PENDUKUNG | `lampiran/perhitungan-manual.xlsx` tetap tersedia sebagai dokumen kerja dan tidak disisipkan ke laporan; validasi terakhir 2.155 formula dan 0 error |
| Reproduksibilitas | Pipeline Python, dependencies, generator workbook, dan instruksi build | LULUS | README, `requirements.txt`, catatan verifikasi |
| Privasi | Luaran final tidak memuat email, nama responden, atau NIM responden | LULUS | Pemeriksaan teks PDF; dataset analisis hanya ID berkode |
| Pengumpulan | ZIP hanya memuat dua PDF dengan nama spesifikasi | TERTUNDA | Arsip sebelumnya valid, tetapi harus dibuat ulang setelah `main.pdf` dikompilasi dengan Lampiran 5 |

## Ringkasan QA

Status submission saat ini **belum final** karena `main.pdf` belum dikompilasi ulang dengan Lampiran 5 berbasis LaTeX. Langkah tersisa: kompilasi laporan, periksa halaman Lampiran 5, lalu buat ulang ZIP.

- QA deskriptif: 9/9 pemeriksaan lulus.
- Validasi silang workbook: 17/17 `LULUS`.
- Selisih maksimum workbook terhadap Python: `2,503568×10⁻⁵`, dalam toleransi fungsi distribusi spreadsheet `10⁻⁴`.
- Laporan sebelumnya: PDF A4, 48 halaman tanpa Lampiran 5; versi final belum dikompilasi.
- Slide: PDF 16:9, 13 halaman.
- ZIP: tepat 2 entri PDF; tidak memasukkan source code, workbook, dataset, atau CSV beridentitas.
- Identitas final: Kelas RC, Kelompok 3, lima anggota.

Peringatan nonfatal yang tersisa hanya `Underfull \hbox`/font warning pada bagian tertentu slide dan laporan sementara; tidak ada error LaTeX atau PDF rusak. Packaging final menunggu kompilasi ulang laporan yang memuat Lampiran 5.
