# Roadmap Project

## Status akhir

Semua fase pengerjaan tugas besar telah selesai secara sementara dan diverifikasi pada 9 Desember 2026. Lampiran 5 sengaja dikeluarkan sementara dari laporan agar workbook dapat diedit manual terlebih dahulu. Keluaran `dist/` yang ada merupakan paket sebelumnya dan harus dibangun ulang setelah revisi workbook selesai.

| Fase | Cakupan | Status |
|---:|---|---:|
| 1 | Validasi sumber survei, pembersihan format, dan dataset berkode | Selesai |
| 2 | Statistika deskriptif dan dokumentasi awal | Selesai |
| 3 | Inferensi parameter, uji rata-rata, uji variansi, regresi, dan diagnostik | Selesai |
| 4 | Integrasi hasil ke laporan LaTeX dan pemeriksaan struktur | Selesai |
| 5 | Pembuatan serta validasi slide Beamer | Selesai |
| 6 | Uraian perhitungan manual berbasis workbook, evaluasi LibreOffice, dan integrasi PDF | Selesai |
| 7 | Audit kepatuhan, validasi statistik/dokumen, pemeriksaan privasi, dan packaging final | Selesai sementara; packaging menunggu revisi Lampiran 5 |

## Kriteria kelulusan final

- Laporan sementara tanpa Lampiran 5: 48 halaman PDF A4; setelah workbook selesai diedit dan Lampiran 5 diaktifkan kembali, jumlah halaman perlu diverifikasi ulang.
- Slide final: 13 halaman PDF 16:9.
- Workbook: 11 lembar, 2.155 formula aktif, 0 error formula setelah kalkulasi LibreOffice.
- Validasi silang workbook–Python: 17/17 `LULUS`; selisih maksimum `2,503568×10⁻⁵`.
- QA dataset/deskriptif: 9/9 pemeriksaan lulus.
- ZIP final: tepat dua PDF sesuai spesifikasi, tanpa source code, workbook, dataset, atau CSV beridentitas.
- Identitas keluaran: Kelas RC, Kelompok 3, lima anggota.

Rincian compliance matrix dan bukti audit tersedia di `docs/compliance-matrix-phase7.md`. Arsip `dist/` sengaja tidak dilacak Git agar source repository tidak tercampur dengan berkas pengumpulan lokal.
