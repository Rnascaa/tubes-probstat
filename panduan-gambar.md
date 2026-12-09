# Panduan gambar laporan

Simpan PDF setiap gambar di `gambar/figure/` dengan nama pada tabel. Salinan PNG dengan nama dasar yang sama disimpan otomatis di folder khusus `gambar/png/` pada resolusi 300 dpi untuk pratinjau atau penggunaan di luar LaTeX. Posisi, nomor, dan caption mengikuti naskah. Lebar yang disarankan adalah 12,5–13 cm. LaTeX membatasi ukuran gambar ke 94% lebar bidang teks dan 43% tinggi bidang teks sambil menjaga proporsi.

| Gambar dan label | Nama berkas | Lokasi | Rancangan |
| --- | --- | --- | --- |
| 3.1 · `fig:histogram_xy` | `histogram_xy.pdf` | §3.1, setelah distribusi frekuensi | Dua panel sejajar, tinggi sekitar 5–6 cm |
| 3.2 · `fig:selang_normal` | `selang_normal.pdf` | §3.1, selang rata-rata | Dua panel sejajar, tinggi sekitar 5–6 cm |
| 3.3 · `fig:selang_chi` | `selang_chi_kuadrat.pdf` | §3.1, selang variansi | Dua panel sejajar, tinggi sekitar 5–6 cm |
| 3.4 · `fig:uji_rata` | `uji_rata_rata.pdf` | §3.2, setelah tabel keputusan | Susunan 3 × 3, tinggi sekitar 9–10 cm |
| 3.5 · `fig:distribusi_f` | `distribusi_f.pdf` | §3.4, setelah tabel titik kritis | Dua panel sejajar, tinggi sekitar 6 cm |
| 3.6 · `fig:regresi` | `regresi_xy.pdf` | §3.5, koefisien dan korelasi | Satu panel, tinggi sekitar 7 cm |
| 3.7 · `fig:diagnostik` | `diagnostik_regresi.pdf` | §3.5, setelah diagnostik | Tiga panel dalam dua baris, tinggi sekitar 8–9 cm |

Semua data pendukung berada di [hasil analisis lanjutan](analisis/2026-12-01/lanjutan/hasil/). Angka dalam CSV dan JSON memakai titik desimal. Untuk label gambar berbahasa Indonesia, gunakan koma.

## Gambar 3.1 · Histogram

**Caption** · Histogram durasi bermain game ($X$) dan belajar mandiri ($Y$) selama tujuh hari pada 108 responden.

- Ambil kelas dan frekuensi dari [histogram.csv](analisis/2026-12-01/lanjutan/hasil/histogram.csv). Lebar setiap kelas 10 jam, dari 0 ke 90 untuk $X$ dan dari 0 ke 80 untuk $Y$. Setiap kelas mencakup batas kiri dan mengecualikan batas kanan, kecuali kelas terakhir yang tertutup pada kedua batas.
- Sumbu mendatar bertuliskan “Durasi bermain game (jam/7 hari)” dan “Waktu belajar mandiri (jam/7 hari)”. Sumbu tegak bertuliskan “Frekuensi (responden)”. Gunakan skala frekuensi yang sama hingga 80 dan anotasi $n=108$ pada setiap panel.
- Periksa jumlah frekuensi tiap panel. Batang pertama harus memuat 74 pengamatan untuk $X$ dan 45 untuk $Y$. Pastikan nol masuk kelas pertama dan $Y=70$ masuk kelas $[70;80]$.

## Gambar 3.2 · Selang rata-rata

**Caption** · Daerah tengah 90% dan 95% pada distribusi normal baku untuk penaksiran rata-rata $X$ dan $Y$.

- Gunakan kurva $N(0,1)$ pada sumbu $z$ dari −4 hingga 4. Sumbu tegak bertuliskan “Kepadatan probabilitas”. Tandai pusat $0$ pada tiap panel.
- Pada panel 90%, tandai $z=\pm1{,}6449$ dan arsir area tengah 0,90 dengan 0,05 di tiap ekor. Pada panel 95%, tandai $\pm1{,}9600$ dan arsir area tengah 0,95 dengan 0,025 di tiap ekor.
- Periksa bahwa dua panel berlaku untuk $X$ dan $Y$. Konversi tiap nilai kritis dengan $\bar z\pm z^* SE$ untuk mendapatkan batas pada skala durasi. Nilai $SE_X=1{,}1620$ dan $SE_Y=1{,}3305$ beserta batas selang tersedia di [interval.csv](analisis/2026-12-01/lanjutan/hasil/interval.csv).

## Gambar 3.3 · Selang variansi

**Caption** · Daerah tengah 90% dan 95% pada distribusi $\chi^2_{107}$ untuk penaksiran variansi $X$ dan $Y$.

- Gunakan distribusi chi-kuadrat dengan 107 derajat kebebasan. Sumbu mendatar bertuliskan “Nilai pivot chi-kuadrat” dengan rentang saran 55–165. Sumbu tegak bertuliskan “Kepadatan probabilitas”.
- Pada panel 90%, tandai 84,1273 dan 132,1444 serta arsir area tengah 0,90. Pada panel 95%, tandai 80,2668 dan 137,5167 serta arsir area tengah 0,95. Tandai peluang ekor masing-masing 0,05 dan 0,025.
- Periksa kuantil terhadap [interval.csv](analisis/2026-12-01/lanjutan/hasil/interval.csv). Kuantil atas di sumbu menjadi penyebut batas bawah selang variansi.

## Gambar 3.4 · Uji rata-rata

**Caption** · Daerah penolakan uji Student-$t_{107}$ satu arah kiri, satu arah kanan, dan dua arah pada tiga taraf signifikansi.

- Gunakan $t_{107}$, sumbu $t$ dari −4 hingga 4, dan sumbu “Kepadatan probabilitas”. Beri garis vertikal pada $t_{\mathrm{hitung}}=1{,}2387$ di setiap panel. Gunakan baris untuk arah uji dan kolom untuk tingkat kepercayaan.
- Arsir daerah penolakan sesuai tabel. Cocokkan titik kritis dengan [uji_rata_rata.csv](analisis/2026-12-01/lanjutan/hasil/uji_rata_rata.csv).

| Tingkat | Ekor kiri | Ekor kanan | Dua ekor |
| --- | --- | --- | --- |
| 90% | $t<-1{,}2895$, luas 0,10 | $t>1{,}2895$, luas 0,10 | $\lvert t\rvert>1{,}6592$, luas 0,05 tiap ekor |
| 95% | $t<-1{,}6592$, luas 0,05 | $t>1{,}6592$, luas 0,05 | $\lvert t\rvert>1{,}9824$, luas 0,025 tiap ekor |
| 99% | $t<-2{,}3617$, luas 0,01 | $t>2{,}3617$, luas 0,01 | $\lvert t\rvert>2{,}6226$, luas 0,005 tiap ekor |

Periksa bahwa $t_{\mathrm{hitung}}$ berada di luar arsiran pada kesembilan panel. Arsiran menunjukkan daerah penolakan.

## Gambar 3.5 · Distribusi F

**Caption** · Rasio variansi $Y$ pada kurva $F_{58,48}$ dengan titik ekor kanan dan batas penolakan dua arah.

- Gunakan kurva $F_{58,48}$ dengan sumbu $F$ dari 0 hingga sekitar 2,7 dan sumbu “Kepadatan probabilitas”. Tandai $F_{\mathrm{hitung}}=0{,}6944$ pada kedua panel.
- Pada panel $\alpha=0{,}05$, tandai $f_{0{,}05}=1{,}5901$ dengan garis putus-putus dan arsir daerah $F<0{,}5829$ serta $F>1{,}7401$ dengan luas 0,025 di masing-masing ekor.
- Pada panel $\alpha=0{,}01$, tandai $f_{0{,}01}=1{,}9343$ dengan garis putus-putus dan arsir daerah $F<0{,}4910$ serta $F>2{,}0801$ dengan luas 0,005 di masing-masing ekor.
- Periksa letak titik terhadap [titik_f.csv](analisis/2026-12-01/lanjutan/hasil/titik_f.csv). Gunakan arsiran keputusan dua arah dan garis berlabel untuk titik ekor kanan yang diminta.

## Gambar 3.6 · Regresi

**Caption** · Diagram pencar durasi bermain dan waktu belajar mandiri dengan garis kuadrat terkecil untuk 108 pasangan.

- Gunakan kolom $X$ dan $Y$ dari [koordinat_regresi.csv](analisis/2026-12-01/lanjutan/hasil/koordinat_regresi.csv). Sumbu mendatar “Durasi bermain game (jam/7 hari)” dapat memakai skala 0–90. Sumbu tegak “Waktu belajar mandiri (jam/7 hari)” dapat memakai skala 0–75.
- Tumpang tindih titik dapat ditunjukkan dengan transparansi atau luas titik yang proporsional dengan frekuensi. Pertahankan lokasi asli tiap koordinat. Periksa total frekuensi 108, termasuk pasangan yang berulang.
- Garis dengan presisi penuh memakai $a=13{,}2873623546$ dan $b=0{,}3015551339$. Gambarkan garis utama dari $X=0$ sampai $84$ dan beri anotasi $\widehat Y=13{,}2874+0{,}3016X$. Jika menampilkan $X=90$, tandai ekstrapolasi dengan segmen putus-putus terpisah dan nilai taksiran 40,4273.

## Gambar 3.7 · Diagnostik regresi

**Caption** · Diagnostik regresi melalui grafik residual, kuantil normal, dan jarak Cook.

- Panel residual memakai sumbu mendatar “Nilai taksiran (jam/7 hari)” dari `y_hat` dan sumbu tegak “Residual (jam/7 hari)” dari `residual` pada [koordinat_regresi.csv](analisis/2026-12-01/lanjutan/hasil/koordinat_regresi.csv). Tandai garis residual nol.
- Panel Q–Q memakai sumbu mendatar “Kuantil normal teoretis” dan sumbu tegak “Residual terurut (jam/7 hari)” dari [qq_residual.csv](analisis/2026-12-01/lanjutan/hasil/qq_residual.csv). Garis referensi dapat memakai dua kuartil.
- Panel Cook memakai urutan respons 1–108 pada sumbu mendatar dan `cook` pada sumbu tegak “Jarak Cook”. Tandai ambang $4/108=0{,}0370$, tujuh nilai yang melampauinya, dan kode R032 pada maksimum $0{,}8597$. R032 merupakan kode data berkode.
- Periksa secara visual apakah sebaran residual berubah menurut nilai taksiran, apakah terdapat kelengkungan, dan seberapa jauh kedua ekor Q–Q menyimpang dari garis. Tinjau titik bertanda Cook sebelum menambahkan interpretasi visual ke laporan.

Setelah tujuh gambar dipasang, kompilasi ulang dan periksa urutan gambar, caption, keterbacaan angka dan arsiran, rujukan silang, serta perubahan pemenggalan halaman. Periksa kembali bahwa gambar hanya memakai data berkode dan ringkasan agregat.
