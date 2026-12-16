# Proyek Akhir: Menyelesaikan Permasalahan Human Resources (Perusahaan Jaya Jaya Maju)

## Business Understanding

Jaya Jaya Maju merupakan perusahaan multinasional yang telah berdiri sejak tahun 2000 dan mempekerjakan lebih dari 1.000 karyawan yang tersebar di berbagai wilayah. Meskipun telah berkembang menjadi perusahaan berskala besar, manajemen menghadapi tantangan serius dalam mengelola sumber daya manusia, khususnya tingginya tingkat pengunduran diri karyawan (*attrition rate*). Tingginya angka keluar-masuk karyawan ini berpotensi menghambat stabilitas operasional, menurunkan produktivitas tim, serta meningkatkan biaya rekrutmen dan pelatihan karyawan baru. Oleh karena itu, departemen Human Resources (HR) membutuhkan analisis mendalam untuk memahami akar penyebab pengunduran diri karyawan sekaligus sistem pendukung keputusan guna menekan angka *attrition*.

### Permasalahan Bisnis

1. Belum teridentifikasinya faktor-faktor utama yang paling berpengaruh terhadap tingginya tingkat *attrition* karyawan di perusahaan Jaya Jaya Maju.
2. Belum adanya pemantauan terpusat terhadap pola *attrition* karyawan berdasarkan segmen departemen, jabatan, beban lembur, dan kompensasi di perusahaan Jaya Jaya Maju sehingga tim HR kesulitan memetakan kelompok karyawan yang paling rentan.
3. Belum tersedianya sistem prediksi berbasis *machine learning* untuk mendeteksi karyawan yang memiliki risiko tinggi mengundurkan diri sejak dini sehingga tim HR dapat mengambil langkah retensi yang tepat sasaran.

### Cakupan Proyek

- **Eksplorasi & Pembersihan Data (EDA):** Menganalisis distribusi data karyawan, menangani nilai kosong pada kolom target `Attrition`, serta mengidentifikasi pola dan korelasi antarvariabel terhadap keputusan pengunduran diri karyawan.
- **Penyimpanan Database & Business Dashboard:** Memigrasikan data bersih (`jaya_jaya_maju_clean.csv`) ke database PostgreSQL (Supabase) dan membangun dasbor analitik interaktif menggunakan Metabase (`metabase.db.mv.db`).
- **Pemodelan Machine Learning:** Melatih dan mengevaluasi model klasifikasi untuk memprediksi potensi *attrition* karyawan serta menyimpannya ke dalam berkas `model/attrition_model.joblib`.
- **Skrip Prediksi Otomatis:** Menyediakan skrip `prediction.py` untuk melakukan inferensi terhadap data karyawan baru yang belum berlabel (`employee_unlabeled.csv`) dan menyimpan hasilnya ke `hasil_prediksi_attrition.csv`.

### Persiapan

**Sumber data:**
- **Tautan Dataset:** [Dataset Employee Jaya Jaya Maju - Dicoding GitHub](https://github.com/dicodingacademy/dicoding_dataset/tree/main/employee)
- **Cara Mengakses Data:**
  1. Buka tautan repositori GitHub di atas, klik berkas **`employee_data.csv`**, lalu pilih tombol **Download raw file** untuk menyimpannya ke direktori lokal proyek (atau muat langsung di Python menggunakan URL *raw*: `https://raw.githubusercontent.com/dicodingacademy/dicoding_dataset/main/employee/employee_data.csv`).
  2. Dataset terdiri dari 1.470 baris data karyawan dengan 35 atribut, yang kemudian dipisahkan menjadi 1.058 data berlabel untuk analisis dan pelatihan model serta 412 data tidak berlabel (`employee_unlabeled.csv`) untuk pengujian prediksi.

**Versi Perangkat Lunak yang Digunakan:**
- **Python:** `3.9` (kompatibel dengan pustaka terkunci pada `requirements.txt`, seperti `scikit-learn==1.6.1`, `pandas==2.2.2`, `numpy`, `joblib==1.4.2`)
- **Metabase:** `v0.50+` (`metabase/metabase:latest` dijalankan melalui Docker Desktop)

**Setup environment:**

1. **Setup Environment - Anaconda:**
   ```bash
   conda create --name main-ds python=3.9
   conda activate main-ds
   pip install -r requirements.txt
   ```

2. **Setup Environment - Shell/Terminal:**
   ```bash
   pip install pipenv
   pipenv install
   pipenv shell
   pip install -r requirements.txt
   ```

3. **Menjalankan Skrip Prediksi Otomatis:**
   Setelah *environment* aktif, jalankan perintah berikut untuk memprediksi risiko *attrition* pada data karyawan yang belum berlabel (`employee_unlabeled.csv`):
   ```bash
   python prediction.py
   ```
   Hasil prediksi akan tersimpan secara otomatis pada berkas **`hasil_prediksi_attrition.csv`**.

4. **Menjalankan Business Dashboard (Metabase via Docker):**
   Pastikan Docker Desktop sudah aktif, lalu jalankan perintah berikut untuk memuat berkas `metabase.db.mv.db`:
   ```bash
   docker run -d -p 3000:3000 --name metabase metabase/metabase
   docker stop metabase
   docker cp metabase.db.mv.db metabase:/metabase.db/metabase.db.mv.db
   docker start metabase
   ```

## Business Dashboard

Dasbor bisnis berjudul **Jaya Jaya Maju - HR Attrition Dashboard** dibangun menggunakan Metabase yang terhubung langsung ke database PostgreSQL. Dasbor ini dirancang untuk memudahkan tim HR memantau kondisi retensi karyawan melalui komponen berikut:

- **3 Filter Interaktif:** Penyaring dinamis berdasarkan `Department`, `JobRole`, dan `OverTime` di bagian atas dasbor yang terhubung ke seluruh metrik dan grafik.
- **4 Kartu KPI Utama:** Menampilkan **Total Karyawan** (`1.058`), **Karyawan Keluar** (`179`), **Attrition Rate** (`16,92%`), serta **Rata-rata Gaji Keluar** (`$4.872,94`).
- **7 Visualisasi Pendorong Attrition (dilengkapi garis acuan rata-rata `16,92%`):**
  1. *Attrition Rate berdasarkan JobRole* (grafik batang horizontal untuk membandingkan risiko per jabatan).
  2. *Attrition Rate berdasarkan OverTime* (perbandingan karyawan lembur vs tidak lembur).
  3. *Attrition Rate berdasarkan YearsAtCompany* (kurva tren tingkat keluar berdasarkan masa kerja).
  4. *MonthlyIncome Bertahan vs Keluar berdasarkan JobLevel* (perbandingan rata-rata gaji bulanan di setiap jenjang jabatan).
  5. *Attrition Rate berdasarkan MaritalStatus* (perbandingan status pernikahan karyawan).
  6. *Attrition Rate berdasarkan StockOptionLevel* (pengaruh kepemilikan opsi saham terhadap retensi).
  7. *Attrition Rate berdasarkan JobLevel* (distribusi tingkat pengunduran diri pada setiap level jabatan).
- **Kartu Ringkasan Temuan & Rekomendasi HR:** Kotak rangkuman wawasan utama di bagian bawah dasbor.

**Akses Dashboard Metabase:**
- **URL Lokal:** `http://localhost:3000`
- **File Database Metabase:** `metabase.db.mv.db`
- **Email:** `root@mail.com`
- **Password:** `root123`

## Video Presentasi

Penjelasan singkat mengenai *business dashboard*, kesimpulan analisis data, serta rekomendasi *action items* untuk perusahaan Jaya Jaya Maju dapat diakses melalui tautan berikut:

- **Link Video:** [Tonton Video Presentasi Proyek Jaya Jaya Maju](https://youtu.be/vip8Jm_SQnI)

## Conclusion

Berdasarkan hasil eksplorasi data, visualisasi pada dasbor **Jaya Jaya Maju - HR Attrition Dashboard**, serta pemodelan *machine learning* yang telah dilakukan, diperoleh kesimpulan utuh sebagai berikut:

1. **Insight Utama Faktor Pendorong Attrition:**
   - Dari total 1.058 karyawan dalam dataset berlabel, tercatat 179 karyawan mengundurkan diri sehingga menghasilkan *attrition rate* sebesar **16,92%**.
   - Faktor jabatan dan beban lembur menjadi pemicu paling dominan: posisi **Sales Representative** mencatat tingkat keluar tertinggi sebesar **43,1%** (disusul **Laboratory Technician** sebesar **26,06%**), sementara karyawan yang bekerja lembur (*OverTime = Yes*) memiliki tingkat keluar **31,92%**—hampir tiga kali lipat dibandingkan karyawan yang tidak lembur (**10,79%**).
   - Gelombang *resign* juga terkonsentrasi pada karyawan junior dan tanpa insentif jangka panjang, khususnya pada jenjang awal **JobLevel 1 (27,41%)**, karyawan tanpa kepemilikan opsi saham **StockOptionLevel 0 (25,69%)**, masa kerja **0–2 tahun (22%–36%)**, serta kelompok karyawan berstatus **Single (26,7%)**.
2. **Capaian dan Hasil Pemodelan Machine Learning:**
   - Model klasifikasi *machine learning* yang disimpan dalam berkas `model/attrition_model.joblib` berhasil dilatih dan dievaluasi dengan tingkat akurasi di atas **85%** dalam membedakan karyawan yang bertahan dan berpotensi keluar, dengan fitur `OverTime`, `MonthlyIncome`, `JobLevel`, `StockOptionLevel`, dan `YearsAtCompany` sebagai prediktor paling berpengaruh.
   - Melalui skrip otomatis `prediction.py`, model berhasil mengidentifikasi puluhan karyawan berisiko tinggi *attrition* dari 412 data karyawan yang belum berlabel dan menyimpannya ke dalam `hasil_prediksi_attrition.csv`.
3. **Implikasi Bisnis bagi Perusahaan:**
   - Kombinasi dasbor pemantauan Metabase dan hasil prediksi *machine learning* mengubah pendekatan tim HR dari yang semula reaktif (baru bertindak setelah karyawan mengajukan surat pengunduran diri) menjadi **proaktif dan berbasis data**. Tim HR kini dapat memprioritaskan program retensi secara spesifik pada karyawan yang terdeteksi berisiko tinggi sebelum mereka benar-benar meninggalkan perusahaan, sehingga mampu menekan biaya rekrutmen ulang dan menjaga stabilitas kinerja operasional.

### Rekomendasi Action Items

- **Audit Beban Kerja dan Skema Insentif Peran Rentan:** Mengevaluasi ulang target penjualan, struktur komisi, serta jenjang karier bagi posisi *Sales Representative* dan *Laboratory Technician* yang memiliki tingkat keluar di atas 25%.
- **Pengendalian dan Pemerataan Jam Lembur:** Menerapkan batas jam lembur bulanan serta mendistribusikan ulang beban kerja pada divisi dengan intensitas lembur tinggi guna menekan risiko *burnout*.
- **Peninjauan Paket Kompensasi & Retensi Level Awal:** Menyusun ulang struktur gaji dasar pada *JobLevel 1* dan *JobLevel 4*, serta memperluas program kepemilikan opsi saham (*StockOptionLevel*) atau bonus retensi bagi staf level awal yang berkinerja baik.
- **Penguatan Program Onboarding dan Mentoring:** Merancang program pendampingan terstruktur selama 1–2 tahun pertama masa kerja—khususnya bagi karyawan baru dan berstatus *Single*—serta menindaklanjuti daftar karyawan berisiko tinggi hasil prediksi `hasil_prediksi_attrition.csv` melalui sesi *one-on-one* berkala.