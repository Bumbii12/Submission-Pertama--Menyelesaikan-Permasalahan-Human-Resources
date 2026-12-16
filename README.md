# Proyek Akhir: Menyelesaikan Permasalahan Human Resources (Perusahaan Jaya Jaya Maju)

## Business Understanding

Jaya Jaya Maju merupakan perusahaan multinasional yang telah berdiri sejak tahun 2000 dan mempekerjakan lebih dari 1.000 karyawan yang tersebar di berbagai wilayah. Meskipun telah berkembang menjadi perusahaan berskala besar, manajemen menghadapi tantangan serius dalam mengelola sumber daya manusia, khususnya tingginya tingkat pengunduran diri karyawan (*attrition rate*) yang mencapai **16,92%** (179 karyawan keluar dari total 1.058 data karyawan berlabel). Tingginya angka keluar-masuk karyawan ini berpotensi menghambat produktivitas operasional sekaligus meningkatkan biaya rekrutmen dan pelatihan karyawan baru.

### Permasalahan Bisnis

1. Belum teridentifikasinya faktor-faktor utama yang paling berpengaruh terhadap tingginya tingkat *attrition* karyawan di perusahaan Jaya Jaya Maju.
2. Departemen Human Resources (HR) memerlukan dasbor pemantauan interaktif untuk melacak rasio *attrition* secara menyeluruh maupun berdasarkan segmen departemen, jabatan, beban lembur, dan kompensasi.
3. Belum tersedianya sistem prediksi berbasis *machine learning* untuk mendeteksi karyawan yang memiliki risiko tinggi mengundurkan diri sejak dini sehingga tim HR dapat mengambil langkah retensi yang tepat sasaran.

### Cakupan Proyek

* **Eksplorasi & Pembersihan Data (EDA):** Menganalisis distribusi data karyawan, menangani nilai kosong pada kolom target `Attrition`, serta mengidentifikasi korelasi antarvariabel terhadap keputusan pengunduran diri karyawan.
* **Penyimpanan Database & Business Dashboard:** Memigrasikan data bersih (`jaya_jaya_maju_clean.csv`) ke database PostgreSQL (Supabase) dan membangun dasbor analitik interaktif menggunakan Metabase (`metabase.db.mv.db`).
* **Pemodelan Machine Learning:** Melatih dan mengevaluasi model klasifikasi untuk memprediksi potensi *attrition* karyawan serta menyimpannya ke dalam berkas `model/attrition_model.joblib`.
* **Skrip Prediksi Otomatis:** Menyediakan skrip `prediction.py` untuk melakukan inferensi terhadap data karyawan baru yang belum berlabel (`employee_unlabeled.csv`) dan menyimpan hasilnya ke `hasil_prediksi_attrition.csv`.

### Persiapan

**Sumber data:** Dataset Human Resources Jaya Jaya Maju (`employee_data.csv`) yang terdiri dari 1.470 baris data karyawan dengan 35 atribut, terbagi menjadi 1.058 data berlabel untuk analisis dan pelatihan model serta 412 data tidak berlabel (`employee_unlabeled.csv`) untuk pengujian prediksi.

**Setup environment:**

1. Pastikan Python 3.9+ dan Docker Desktop sudah terpasang di perangkat.
2. Instal seluruh pustaka Python yang dibutuhkan melalui terminal pada direktori proyek:
   ```bash
   pip install -r requirements.txt
   ```
3. Untuk menjalankan skrip prediksi pada data karyawan yang belum berlabel:
   ```bash
   python prediction.py
   ```
4. Untuk menjalankan ulang Metabase beserta dasbor yang sudah tersimpan di file `metabase.db.mv.db`:
   ```bash
   docker run -d -p 3000:3000 --name metabase metabase/metabase
   docker stop metabase
   docker cp metabase.db.mv.db metabase:/metabase.db/metabase.db.mv.db
   docker start metabase
   ```

## Business Dashboard

Dasbor bisnis berjudul **Jaya Jaya Maju - HR Attrition Dashboard** dibangun menggunakan Metabase yang terhubung langsung ke database PostgreSQL. Dasbor ini dirancang untuk memudahkan tim HR memantau kondisi retensi karyawan melalui komponen berikut:

* **3 Filter Interaktif:** Penyaring dinamis berdasarkan `Department`, `JobRole`, dan `OverTime` di bagian atas dasbor yang terhubung ke seluruh metrik dan grafik.
* **4 Kartu KPI Utama:** Menampilkan **Total Karyawan** (`1.058`), **Karyawan Keluar** (`179`), **Attrition Rate** (`16,92%`), serta **Rata-rata Gaji Keluar** (`$4.872,94`).
* **7 Visualisasi Pendorong Attrition (dilengkapi garis acuan rata-rata `16,92%`):**
  1. *Attrition Rate berdasarkan JobRole* (grafik batang horizontal untuk membandingkan risiko per jabatan).
  2. *Attrition Rate berdasarkan OverTime* (perbandingan karyawan lembur vs tidak lembur).
  3. *Attrition Rate berdasarkan YearsAtCompany* (kurva tren tingkat keluar berdasarkan masa kerja).
  4. *MonthlyIncome Bertahan vs Keluar berdasarkan JobLevel* (perbandingan rata-rata gaji bulanan di setiap jenjang jabatan).
  5. *Attrition Rate berdasarkan MaritalStatus* (perbandingan status pernikahan karyawan).
  6. *Attrition Rate berdasarkan StockOptionLevel* (pengaruh kepemilikan opsi saham terhadap retensi).
  7. *Attrition Rate berdasarkan JobLevel* (distribusi tingkat pengunduran diri pada setiap level jabatan).
* **Kartu Ringkasan Temuan & Rekomendasi HR:** Kotak rangkuman wawasan utama di bagian bawah dasbor.

**Akses Dashboard Metabase:**
* **URL Lokal:** `http://localhost:3000`
* **File Database Metabase:** `metabase.db.mv.db`
* **Email:** `root@mail.com`
* **Password:** `root123`

## Video Presentasi

Penjelasan singkat mengenai *business dashboard*, kesimpulan analisis data, serta rekomendasi *action items* untuk perusahaan Jaya Jaya Maju dapat diakses melalui tautan berikut:

* **Link Video:** [Tonton Video Presentasi Proyek Jaya Jaya Maju](https://youtu.be/vip8Jm_SQnI)

## Conclusion

Berdasarkan hasil eksplorasi data dan analisis pada dasbor **Jaya Jaya Maju - HR Attrition Dashboard**, diperoleh beberapa kesimpulan utama sebagai berikut:

1. **Tingkat Attrition Keseluruhan Tinggi:** Dari total 1.058 karyawan aktif dalam dataset berlabel, sebanyak 179 karyawan tercatat mengundurkan diri sehingga menghasilkan *attrition rate* perusahaan sebesar **16,92%**.
2. **Kerentanan pada Jabatan Tertentu:** Posisi **Sales Representative** mencatat tingkat pengunduran diri tertinggi sebesar **43,1%**, diikuti oleh **Laboratory Technician** (**26,06%**) dan **Human Resources** (**20%**).
3. **Beban Lembur sebagai Pemicu Kuat:** Karyawan yang bekerja lembur (*OverTime = Yes*) memiliki tingkat *attrition* sebesar **31,92%**, hampir tiga kali lipat dibandingkan karyawan yang tidak lembur (**10,79%**).
4. **Konsentrasi pada Karyawan Junior & Tanpa Insentif Saham:** Gelombang *resign* didominasi oleh karyawan pada jenjang awal **JobLevel 1 (27,46%)**, karyawan tanpa kepemilikan opsi saham **StockOptionLevel 0 (25,69%)**, serta kelompok karyawan berstatus **Single (26,7%)**.
5. **Kesenjangan Kompensasi:** Rata-rata gaji bulanan karyawan yang mengundurkan diri tercatat sebesar **$4.872,94**, dengan selisih gaji yang cukup terlihat pada level jabatan menengah hingga senior dibandingkan karyawan yang bertahan.

### Rekomendasi Action Items

* **Audit Beban Kerja dan Skema Insentif Peran Rentan:** Mengevaluasi ulang target penjualan, struktur komisi, serta jenjang karier bagi posisi *Sales Representative* dan *Laboratory Technician* yang memiliki tingkat keluar di atas 25%.
* **Pengendalian dan Pemerataan Jam Lembur:** Menerapkan batas jam lembur bulanan serta mendistribusikan ulang beban kerja pada divisi dengan intensitas lembur tinggi guna menekan risiko *burnout*.
* **Peninjauan Paket Kompensasi & Retensi Level Awal:** Menyusun ulang struktur gaji dasar dan memperluas program kepemilikan opsi saham (*StockOptionLevel*) atau bonus retensi bagi staf *JobLevel 1* yang berkinerja baik.
* **Penguatan Program Onboarding dan Mentoring:** Merancang program pendampingan terstruktur selama 1–2 tahun pertama masa kerja—khususnya bagi karyawan baru dan berstatus *Single*—untuk meningkatkan keterikatan kerja sejak dini.