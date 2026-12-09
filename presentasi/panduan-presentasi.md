# Panduan presentasi

Deck `slide.tex` dirancang untuk presentasi sekitar **10 menit**. Angka, grafik, dan kesimpulan bersumber dari `analisis/2026-12-01/lanjutan/hasil/inferensi.json` dan laporan final; `slide_data.tex` dibuat oleh `generate_slide_data.py`.

| Slide | Topik | Durasi | Fokus penyampaian |
|---:|---|---:|---|
| 1 | Cover | 0:20 | Perkenalkan topik, kelompok, dan konteks survei. |
| 2 | Latar belakang dan pertanyaan | 0:45 | Jelaskan dua durasi dicatat pada periode tujuh hari yang sama; tegaskan asosiasi bukan kausalitas. |
| 3 | Metodologi | 0:50 | Populasi sasaran, 108 responden, convenience sampling, variabel X/Y, dan privasi. |
| 4 | Statistik deskriptif | 0:55 | Gunakan histogram untuk menunjukkan konsentrasi nilai rendah dan ekor kanan. |
| 5 | Penaksiran parameter | 0:55 | Jelaskan rumus inti dan fokus pada selang 95%; sebut keterbatasan asumsi normalitas. |
| 6 | Uji rata-rata | 0:55 | Tolok ukur hipotetis `μ₀ = 14 jam/minggu (= 14 jam/7 hari)`, statistik `t=1,2387`, dan keputusan sembilan pengujian. |
| 7 | Kelompok dan variansi | 0:55 | Batas median X=3, ukuran kelompok, rasio F, serta Brown–Forsythe sebagai pembanding robust. |
| 8 | Regresi | 1:05 | Terangkan model, arah hubungan, korelasi, dan R² melalui scatter plot. |
| 9 | Uji kemiringan dan diagnostik | 0:55 | Bandingkan hasil klasik dengan HC3; heteroskedastisitas membuat klaim signifikansi perlu hati-hati. |
| 10 | Interpolasi/ekstrapolasi | 0:40 | Bedakan prediksi dalam rentang data dan di luar rentang data. |
| 11 | Interpretasi terintegrasi | 0:45 | Hubungkan hasil deskriptif, uji rata-rata, uji variansi, dan regresi. |
| 12 | Keterbatasan dan kesimpulan | 0:50 | Sampaikan empat jawaban utama dan batas generalisasi. |
| 13 | Referensi | 0:20 | Tampilkan sumber metodologis; lanjutkan ke tanya jawab bila waktu tersedia. |

**Total terjadwal: sekitar 10 menit 55 detik.** Jika waktu tepat 10 menit, ringkas slide 5, 9, dan 13 masing-masing sekitar 15 detik. Jangan membaca tabel baris demi baris; gunakan angka tebal sebagai jangkar narasi.

## Catatan teknis

- `slide.tex` menggunakan rasio `aspectratio=169`.
- Grafik memakai PDF vektor dari `gambar/figure/`; tidak ada data responden beridentitas di deck.
- `Slide-Probstat-Kelas-RC.pdf` adalah nama keluaran lokal karena nomor kelompok tidak tercantum dalam identitas repository. Sebelum pengumpulan, ganti nama mengikuti format spesifikasi: `Slide-Probstat-[Kelas - Kelompok].pdf`.
