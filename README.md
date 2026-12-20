# Proyek Akhir: Menyelesaikan Permasalahan pada Jaya Jaya Institut

## Business Understanding
Jaya Jaya Institut merupakan institusi pendidikan tinggi yang berdiri sejak tahun 2000 dengan reputasi lulusan yang baik. Namun, tingginya tingkat *dropout* mahasiswa menjadi tantangan besar yang memengaruhi keberlangsungan akademik dan reputasi institusi. Oleh karena itu, diperlukan analisis faktor risiko, *dashboard* pemantauan performa mahasiswa, serta sistem deteksi dini agar bimbingan khusus dapat diberikan secepat mungkin.

### Permasalahan Bisnis
1. Faktor-faktor apa saja yang berasosiasi dengan tingginya tingkat *dropout* mahasiswa di Jaya Jaya Institut?
2. Bagaimana karakteristik profil mahasiswa yang memiliki risiko *dropout* lebih tinggi?
3. Bagaimana cara memantau performa mahasiswa secara rutin serta mendeteksi mahasiswa aktif (`Enrolled`) yang berisiko *dropout* lebih dini?

### Cakupan Proyek
1. **Data Understanding:** Inspeksi struktur data (4.424 baris, 37 kolom), pengecekan *missing values* dan duplikat, serta analisis distribusi target (`Graduate`, `Dropout`, `Enrolled`).
2. **Data Preparation / Preprocessing:** Pemisahan data berlabel akhir (`Dropout` dan `Graduate`, `n = 3.630`) untuk pelatihan model biner, sementara data `Enrolled` (`n = 794`) dipisahkan sebagai data inferensi deteksi dini; pembuatan dataset berlabel rapi untuk Looker Studio; dan *stratified train/test split*.
3. **Modeling, Evaluation & Deployment:** Perbandingan model klasifikasi (*Logistic Regression*, *Random Forest*, dll.) menggunakan `Pipeline` dan *5-fold StratifiedKFold*, lalu *deployment* prototipe prediksi ke **Streamlit Community Cloud**.
4. **Business Dashboard:** Pembuatan *dashboard* interaktif di **Looker Studio** untuk memantau KPI dan faktor *dropout*.

### Persiapan
**Sumber data:** `data.csv` (Students' Performance Dataset — Jaya Jaya Institut)

**Setup environment:**
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Business Dashboard
Dashboard dibuat menggunakan **Looker Studio** untuk memantau performa mahasiswa dan faktor-faktor yang berasosiasi dengan *dropout*.
- **KPI Utama:** Total Students (`4,424`), Total Dropout (`1,421`), Total Enrolled (`794`), dan Dropout Rate pada mahasiswa berlabel akhir (`39.15%`).
- **Link Dashboard:** [Dashboard Jaya Jaya Institut](https://datastudio.google.com/reporting/e7e10a72-8976-40f2-8529-99ef6acd5b7e)
  
![Overview & Dropout Risk Factors Jaya Jaya Institut](riana_sk_dicoding-dashboard(1).png)

![Early Warning & Intervention Jaya Jaya Institut](riana_sk_dicoding-dashboard(2).png)

## Menjalankan Sistem Machine Learning
Model terbaik dipilih berdasarkan validasi silang *5-fold StratifiedKFold* dengan fokus pada keseimbangan *Recall* dan *F1-score* kelas `Dropout`.

**Menjalankan prototipe Streamlit secara lokal:**
```bash
streamlit run app.py
```

**Link Prototipe (Streamlit Community Cloud):** [Jaya Jaya Institut](https://penerapan-data-science-jayainstitut.streamlit.app)

## Conclusion
Dari 3.630 mahasiswa dengan status akhir yang tercatat (di luar 794 mahasiswa aktif berstatus `Enrolled`), sebanyak **1.421 mahasiswa (39,15%)** tercatat *dropout* dan **2.209 mahasiswa (60,85%)** berhasil lulus. Tingkat *dropout* tertinggi ditemukan pada mahasiswa yang menunggak biaya kuliah (`Tuition_fees_up_to_date = 0`: **94,03%** vs **30,66%**), berstatus debitur (**75,54%** vs **34,47%**), tidak menerima beasiswa (**48,37%** vs **13,83%**), laki-laki (**56,12%** vs **30,24%**), mengambil kelas malam (**50,74%** vs **37,68%**), serta tidak merantau (**45,94%** vs **33,57%**).

Berdasarkan analisis *permutation importance*, performa akademik di tahun pertama—khususnya jumlah mata kuliah yang lulus di semester 2 (`Curricular_units_2nd_sem_approved`, penurunan PR-AUC **0,2727**) dan semester 1 (`Curricular_units_1st_sem_approved`, **0,1287**)—serta kelancaran pembayaran biaya kuliah (**0,0238**) menjadi prediktor paling dominan. Untuk mendukung intervensi dini, model **Logistic Regression** pada data uji (**n = 726**) mencapai **Recall 0,9401** pada kelas `Dropout`, **Precision 0,8669**, **F1-Score 0,9020**, **ROC-AUC 0,9757**, **PR-AUC 0,9731**, dan akurasi keseluruhan **0,92**. Ketika diterapkan pada **794 mahasiswa aktif (`Enrolled`)**, model memetakan **303 mahasiswa** ke kategori risiko tinggi (probabilitas > 0,7), **195** risiko sedang, dan **296** risiko rendah, sehingga pihak kampus dapat langsung memprioritaskan pendampingan akademik maupun dukungan finansial bagi kelompok risiko tinggi terlebih dahulu.

### Rekomendasi Action Items
- **Action Item 1: Intervensi Dini Keuangan & Pengingat Pembayaran**
  Prioritaskan konseling finansial/skema cicilan bagi mahasiswa dengan status `Tuition_fees_up_to_date = 0` (**94,03%**) dan `Debtor = 1` (**75,54%**). *Penanggung jawab:* Bagian Keuangan & Kemahasiswaan.
- **Action Item 2: Program Bimbingan Akademik Berbasis Skor Risiko**
  Jadwalkan *mentoring* wajib bagi mahasiswa aktif (`Enrolled`) yang lulus mata kuliah semester 1 di bawah 3 unit atau terdeteksi berisiko tinggi oleh aplikasi Streamlit. *Penanggung jawab:* Dosen Wali & Unit Layanan Akademik.
- **Action Item 3: Perluasan Dukungan Beasiswa & Fleksibilitas Kelas Malam**
  Evaluasi akses beasiswa dan dukungan belajar bagi mahasiswa non-beasiswa (**48,37%**) serta mahasiswa kelas malam (**50,74%**). *Penanggung jawab:* Manajemen Akademik.
