# Analisis Pengaruh Jam Awal Tidur terhadap Durasi Tidur serta Perbandingan Variansi antar Kelompok Jam Tidur

Tugas Besar Probabilitas dan Statistika
Kelas RA, Semester Ganjil 2026/2027
Program Studi Teknik Informatika, Fakultas Teknologi Industri, Institut Teknologi Sumatera

| No | Nama | NIM |
|---|---|---|
| 1 | Fahri Ahmad Fauzan | 125140049 |
| 2 | Lizzy Adz Dzaki | 125140055 |
| 3 | Razka Radiyas Azzu Afauri | 125140061 |
| 4 | Rafky Subhan Kamil Nasution | 125140067 |
| 5 | Novan Dwi Kristantyo | 125140079 |

## Deskripsi

Repositori ini berisi kode program Python yang kami gunakan untuk membuat seluruh grafik pada laporan tugas besar. Data yang digunakan merupakan data primer hasil survei kuesioner daring pada tanggal 19–21 November 2026 dengan jumlah sampel sebanyak 57 responden berusia 12 hingga 50 tahun. Variabel yang dianalisis adalah sebagai berikut.

1. Variabel independen (X): jam awal tidur. Data jam diubah ke dalam skala desimal yang berlanjut setelah tengah malam, yaitu pukul 21:00 menjadi 21, pukul 00:00 menjadi 24, dan pukul 03:00 menjadi 27.
2. Variabel dependen (Y): durasi tidur harian dalam satuan jam, yaitu rata-rata total lama tidur responden selama satu minggu terakhir.

Nama responden pada file data telah diganti menjadi "Responden 1" sampai "Responden 57" untuk menjaga kerahasiaan identitas responden. Penggantian ini tidak mengubah nilai data yang dianalisis.

## Cara Menjalankan Program

```bash
pip install -r requirements.txt
python visualisasi_tubes.py
```

Program akan membaca file `data_analisa_tubes.xlsx` yang berada di folder yang sama. Apabila file data berada di lokasi lain, lokasi file dapat dituliskan setelah nama program, misalnya `python visualisasi_tubes.py data/data_analisa_tubes.xlsx`.

Seluruh gambar akan tersimpan di folder `gambar/` dengan resolusi 300 dpi. Sebelum membuat gambar, program terlebih dahulu menghitung ulang statistik dari data dan mencocokkannya dengan angka pada laporan. Apabila terdapat angka yang tidak sesuai, program akan berhenti dan menampilkan bagian yang berbeda.

```
├── visualisasi_tubes.py          # kode program utama, satu fungsi untuk setiap gambar
├── data_analisa_tubes.xlsx       # data hasil survei (sheet "Perhitungan")
├── requirements.txt              # daftar library Python yang digunakan
└── gambar/                       # hasil grafik dalam format PNG
```

Library yang digunakan adalah `pandas`, `numpy`, `matplotlib`, `scipy`, dan `openpyxl`. Nilai kritis (tabel t, chi-kuadrat, dan F), selang kepercayaan, serta koefisien regresi pada grafik menggunakan angka yang tertulis pada laporan agar grafik dan laporan selalu sesuai.

---

## Gambar 1. Histogram Distribusi Data Jam Awal Tidur (X)

![Gambar 1](gambar/gambar_01_histogram_jam_awal_tidur.png)

**Alasan pemilihan grafik**

Jam awal tidur merupakan data numerik, sehingga histogram digunakan untuk melihat pada jam berapa sebagian besar responden mulai tidur serta seberapa lebar sebaran datanya.

**Interpretasi**

Sebagian besar responden mulai tidur pada pukul 22:00 hingga 24:00, yaitu sebanyak 30 orang, dengan frekuensi tertinggi pada kelas pukul 22:00–23:00 sebanyak 16 orang. Setelah tengah malam, jumlah responden terus berkurang, tetapi masih terdapat 11 orang yang baru mulai tidur pada pukul 01:00 atau lebih larut.

Sebanyak 37 dari 57 responden (65%) mulai tidur sebelum tengah malam, sedangkan 20 responden (35%) mulai tidur tepat atau setelah pukul 00:00. Kedua angka ini kemudian menjadi jumlah anggota Kelompok 1 dan Kelompok 2 pada uji perbandingan variansi. Selain itu, sebaran data tidak simetris karena sisi kiri berhenti pada pukul 21:00, sedangkan sisi kanan memanjang hingga pukul 03:00.

---

## Gambar 2. Histogram Distribusi Data Durasi Tidur Harian (Y)

![Gambar 2](gambar/gambar_02_histogram_durasi_tidur.png)

**Alasan pemilihan grafik**

Durasi tidur juga merupakan data numerik, sehingga histogram digunakan untuk melihat bentuk sebaran lama tidur responden.

**Interpretasi**

Sebagian besar responden memiliki durasi tidur antara 6 hingga 8 jam per hari, yaitu sebanyak 36 orang. Pada sisi kiri grafik terdapat beberapa responden dengan durasi tidur yang jauh lebih singkat, yaitu dua responden dengan durasi 2,5 jam dan satu responden dengan durasi 4 jam. Bentuk sebaran ini berkebalikan dengan Gambar 1 karena sebarannya memanjang ke arah durasi yang pendek. Kelas 3–4 jam juga tidak memiliki anggota, sehingga dua responden dengan durasi 2,5 jam terlihat terpisah dari kelompok data lainnya.

---

## Gambar 3. Histogram Distribusi Waktu Mulai Tidur Malam

![Gambar 3](gambar/gambar_03_histogram_deskriptif_jam_awal_tidur.png)

**Alasan pemilihan grafik**

Grafik ini menampilkan histogram yang sama dengan Gambar 1 dan menambahkan garis rata-rata, median, modus, serta rentang rata-rata ± simpangan baku. Dengan demikian, hasil perhitungan pada Tabel 3.1.1 dan subbab 3.1.1 dapat dilihat langsung posisinya pada sebaran data.

**Interpretasi**

Rata-rata waktu mulai tidur responden berada pada angka 23,33 atau sekitar pukul 23:20 malam. Sebanyak 40 dari 57 responden (sekitar 70%) berada pada rentang rata-rata ± simpangan baku, yaitu sekitar pukul 21:47 hingga 00:53.

Nilai modus (22,00) lebih kecil daripada median (23,00), dan median lebih kecil daripada rata-rata (23,3326). Urutan ini menunjukkan bahwa sebaran data condong ke kanan, karena sebagian kecil responden yang mulai tidur pada pukul 02:00–03:00 menarik nilai rata-rata ke arah dini hari. Simpangan baku sebesar 1,5479 jam menunjukkan bahwa jam mulai tidur responden umumnya berbeda sekitar satu setengah jam dari rata-ratanya.

---

## Gambar 4. Histogram Distribusi Durasi Tidur Harian

![Gambar 4](gambar/gambar_04_histogram_deskriptif_durasi_tidur.png)

**Alasan pemilihan grafik**

Grafik ini menghubungkan hasil perhitungan pada subbab 3.1.2 (rata-rata 6,5714 jam dan simpangan baku 1,2992 jam) dengan bentuk sebaran data, serta menampilkan standar tidur ideal 7 jam sebagai garis pembanding.

**Interpretasi**

Rata-rata durasi tidur responden adalah 6,5714 jam per hari, sehingga masih berada di bawah standar tidur ideal 7 jam. Namun, nilai median dan modus tepat berada pada 7 jam. Hal ini menunjukkan bahwa sebagian besar responden sebenarnya sudah tidur sekitar 7 jam, sedangkan nilai rata-rata menjadi lebih rendah karena adanya sebagian kecil responden dengan durasi tidur yang sangat singkat, yaitu 2,5 jam dan 4 jam. Ketiga responden tersebut termasuk kelompok yang mulai tidur setelah tengah malam (lihat Gambar 9).

Secara keseluruhan, terdapat 28 dari 57 responden (49%) yang tidur kurang dari 7 jam per hari. Artinya, hampir setengah dari sampel belum memenuhi durasi tidur ideal.

---

## Gambar 5. Kurva Distribusi-t Selang Kepercayaan Rata-Rata (df = 56)

![Gambar 5](gambar/gambar_05_kurva_t_selang_kepercayaan_rata2.png)

**Alasan pemilihan grafik**

Karena simpangan baku populasi (σ) tidak diketahui, selang kepercayaan rata-rata populasi dihitung menggunakan distribusi-t dengan derajat kebebasan df = n − 1 = 56, sesuai dengan subbab 2.2.1. Kurva digambarkan pada skala data asli. Area berwarna oranye menunjukkan selang kepercayaan 90%, sedangkan area berwarna biru muda menunjukkan tambahan lebar untuk selang kepercayaan 95%.

**Interpretasi**

Pada tingkat kepercayaan 95%, rata-rata durasi tidur populasi diperkirakan berada pada rentang 6,226 hingga 6,916 jam, sedangkan rata-rata jam mulai tidur populasi berada pada rentang pukul 22:55 hingga 23:45. Garis standar tidur ideal 7 jam berada di luar selang kepercayaan durasi tidur, karena batas atas selang kepercayaan 95% (6,916 jam) masih lebih kecil daripada 7,0 jam. Hasil ini menjadi petunjuk awal bahwa rata-rata durasi tidur populasi memang berada di bawah standar, dan petunjuk tersebut dibuktikan melalui uji hipotesis pada Gambar 7.

Selang kepercayaan 95% selalu lebih lebar daripada selang kepercayaan 90%. Pada durasi tidur, margin galat bertambah dari 0,288 jam menjadi 0,345 jam. Hal ini wajar karena tingkat keyakinan yang lebih tinggi memerlukan rentang perkiraan yang lebih lebar. Walaupun demikian, kedua selang tetap tergolong sempit, yaitu kurang dari 21 menit ke masing-masing arah, karena galat bakunya kecil (SE = 0,1721).

---

## Gambar 6. Kurva Distribusi Chi-Kuadrat Selang Kepercayaan Variansi (df = 56)

![Gambar 6](gambar/gambar_06_kurva_chi_kuadrat_selang_kepercayaan_variansi.png)

**Alasan pemilihan grafik**

Variansi selalu bernilai positif dan sebarannya tidak simetris, sehingga selang kepercayaan variansi populasi dihitung menggunakan distribusi chi-kuadrat, sesuai dengan subbab 2.2.1. Grafik ini menunjukkan letak keempat nilai kritis chi-kuadrat yang digunakan pada laporan.

**Interpretasi**

Kurva chi-kuadrat berbentuk miring dan tidak simetris seperti kurva t, sehingga selang kepercayaan variansi juga tidak simetris terhadap nilai variansi sampel. Pada tingkat kepercayaan 95%, variansi durasi tidur populasi diperkirakan berada pada rentang 1,203 hingga 2,539.

Nilai kritis sebelah kanan (74,451 dan 78,547) berada lebih jauh dari puncak kurva dibandingkan nilai kritis sebelah kiri (39,818 dan 37,232). Akibatnya, batas atas selang variansi berjarak lebih jauh dari variansi sampel (1,6878) dibandingkan batas bawahnya. Selain itu, selang variansi jam awal tidur (1,708 hingga 3,604) lebih lebar dan lebih tinggi daripada selang variansi durasi tidur (1,203 hingga 2,539). Hal ini menunjukkan bahwa kebiasaan jam mulai tidur responden lebih beragam dibandingkan lama tidurnya.

---

## Gambar 7. Kurva Daerah Penolakan H₀ pada Uji Hipotesis Satu Sampel (t hitung = −2,490)

![Gambar 7](gambar/gambar_07_kurva_daerah_penolakan_uji_hipotesis.png)

**Alasan pemilihan grafik**

Keputusan uji-t satu sampel pada subbab 3.3 ditentukan berdasarkan letak nilai t hitung terhadap daerah penolakan H₀. Grafik dibuat dalam dua bagian karena laporan menguji dua jenis hipotesis, yaitu uji satu arah kiri dan uji dua arah.

**Interpretasi**

Pada kedua bagian grafik, nilai t hitung sebesar −2,490 berada di daerah berwarna merah, yaitu daerah penolakan H₀. Dengan demikian, rata-rata durasi tidur populasi terbukti lebih rendah daripada 7 jam, dan perbedaan tersebut bukan terjadi karena kebetulan dalam pengambilan sampel.

Pada uji satu arah kiri, batas penolakan berada pada −1,673. Pada uji dua arah, batas penolakan lebih ketat, yaitu ±2,003, tetapi nilai t hitung tetap melewati batas tersebut. Hasil ini sejalan dengan Gambar 5, karena nilai 7 jam tidak termasuk dalam selang kepercayaan 95%. Kedua cara pengujian tersebut menghasilkan kesimpulan yang sama.

---

## Gambar 8. Kurva Distribusi-F (v₁ = 19, v₂ = 36) dan Posisi F hitung = 3,701

![Gambar 8](gambar/gambar_08_kurva_distribusi_f.png)

**Alasan pemilihan grafik**

Uji kesamaan dua variansi menggunakan statistik F, yaitu perbandingan antara variansi yang lebih besar dan variansi yang lebih kecil, sesuai dengan subbab 2.2.3 dan 3.4. Kurva F digunakan untuk memperlihatkan seberapa jauh nilai F hitung melewati nilai kritis. Bagian (a) menampilkan kurva secara utuh, sedangkan bagian (b) memperbesar ekor kanan kurva karena daerah penolakan terlihat sangat tipis pada skala penuh.

**Interpretasi**

Nilai F hitung sebesar 3,701 berada jauh di sebelah kanan kedua nilai kritis (2,16 dan 2,76), sehingga H₀ ditolak. Artinya, durasi tidur kelompok yang mulai tidur setelah tengah malam jauh lebih tidak stabil dibandingkan kelompok yang mulai tidur sebelum tengah malam.

Variansi Kelompok 2 (2,4283) hampir empat kali lebih besar daripada variansi Kelompok 1 (0,6562). Jika dinyatakan dalam simpangan baku, nilainya adalah 1,5583 jam berbanding 0,8101 jam. Perbedaan ini juga terlihat pada data. Durasi tidur Kelompok 1 hanya berkisar antara 5 hingga 8,25 jam, sedangkan durasi tidur Kelompok 2 berkisar antara 2,5 hingga 9 jam. Seluruh nilai ekstrem, yaitu 2,5 jam, 2,5 jam, 4 jam, dan 9 jam, berada pada Kelompok 2.

Pada Kelompok 1, sebanyak 13 dari 37 responden (35%) tidur kurang dari 7 jam, sedangkan pada Kelompok 2 jumlahnya mencapai 15 dari 20 responden (75%). Hal ini menunjukkan bahwa kebiasaan mulai tidur setelah tengah malam tidak hanya membuat durasi tidur menjadi lebih singkat, tetapi juga membuat durasi tidur lebih sulit diperkirakan.

---

## Gambar 9. Scatter Plot dan Garis Regresi Linier Hubungan Jam Mulai Tidur terhadap Durasi Tidur

![Gambar 9](gambar/gambar_09_scatter_plot_garis_regresi.png)

**Alasan pemilihan grafik**

Scatter plot merupakan grafik yang paling tepat untuk melihat hubungan antara dua variabel numerik sekaligus menampilkan garis regresi Ŷ = a + bX sesuai dengan subbab 3.5. Beberapa responden memberikan pasangan jawaban (X, Y) yang sama, misalnya pukul 22:00 dengan durasi 7 jam. Oleh karena itu, ukuran titik dibuat sebanding dengan jumlah responden agar tidak ada data yang tertutup oleh titik lain.

**Interpretasi**

Garis regresi Ŷ = 17,789 − 0,481X bergerak menurun dari kiri ke kanan. Artinya, semakin larut seseorang mulai tidur, semakin singkat durasi tidurnya. Setiap penundaan waktu mulai tidur selama 1 jam diperkirakan mengurangi durasi tidur sebesar 0,481 jam atau sekitar 28,9 menit. Pengaruh ini signifikan secara statistik (t hitung = −5,183), tetapi titik-titik data masih cukup tersebar di sekitar garis regresi.

Nilai r = −0,573 dan R² = 32,8% menunjukkan bahwa jam mulai tidur menjelaskan sekitar sepertiga keragaman durasi tidur responden. Penyebaran data paling terlihat pada pukul 00:00, karena tujuh responden yang mulai tidur pada jam yang sama memiliki durasi tidur yang sangat berbeda, yaitu dari 2,5 jam hingga 9 jam. Bagian kanan grafik (area abu-abu atau Kelompok 2) juga terlihat lebih menyebar dibandingkan bagian kiri. Pola ini sesuai dengan hasil uji F pada Gambar 8.

Titik interpolasi pada pukul 23:00 (6,726 jam) sudah berada di bawah garis 7 jam. Artinya, responden yang mulai tidur di sekitar rata-rata jam tidur sampel diperkirakan belum mencapai durasi tidur ideal. Titik ekstrapolasi pada pukul 04:00 (4,321 jam) digambarkan dengan garis putus-putus karena berada di luar rentang data (21,00 hingga 27,00), sehingga hasil prediksinya perlu ditafsirkan dengan hati-hati.
