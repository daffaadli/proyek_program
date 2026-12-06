# AI Usage Log - Proyek Smart Reader

Dokumen ini mencatat pemanfaatan kecerdasan buatan (AI) sebagai asisten belajar selama proses pembuatan aplikasi **Smart Reader** (Perangkum Dokumen PDF Berbasis AI dengan Streamlit).

---

## 1. Informasi Umum
* **AI Tool yang Digunakan:** Claude (Anthropic)
* **Tujuan Penggunaan:**
  1. Mencari penyebab *error* (*debugging*) saat memuat model AI dari Hugging Face.
  2. Memahami cara memuat model perangkum teks dengan `AutoTokenizer` dan `AutoModelForSeq2SeqLM` di aplikasi Streamlit.
  3. Mencari solusi agar hasil rangkuman mengikuti bahasa PDF (Indonesia), dengan model multibahasa `mT5`.
  4. Membantu merapikan tampilan (kartu hasil), serta menyusun `.gitignore`, `requirements.txt`, dan draf dokumentasi proyek.

---

## 2. Contoh Prompt & Interaksi

### Interaksi 1: Error Saat Memuat Model
* **Prompt yang ditulis:**
  > *"jelaskan kenapa program ku ini eror"* (disertai screenshot error)
* **Respons / Bantuan AI:**
  AI menjelaskan bahwa `OSError: Can't load config for 'facebook/bart-large-cnn'` terjadi karena model gagal diunduh. Penyebabnya library `transformers` versi lama (4.17.0), dan setelah di-upgrade, `pipeline("summarization")` sudah tidak tersedia di versi 5 sehingga harus diganti dengan `AutoTokenizer` dan `AutoModelForSeq2SeqLM`.
* **Verifikasi & Modifikasi yang Dilakukan:**
  Saya menguji sendiri koneksi Python ke Hugging Face (hasil status 200), meng-upgrade library, lalu menjalankan ulang aplikasi. Saat muncul `TypeError: cannot unpack non-iterable NoneType object` karena isi fungsi `load_model()` hanya `...`, saya membaca pesan error di terminal, menemukan barisnya, lalu menggantinya dengan kode lengkap.

### Interaksi 2: Hasil Rangkuman Berbahasa Inggris
* **Prompt yang ditulis:**
  > *"Kenapa hasil rangkuman pdf yang aku kirim menjadi bahasa inggris padahal pdf yang aku kirim menggunakan Bahasa indonesia ?"* dan *"Bagaimana caranya agar kesimpulannya sesuai dengan bahasa pdf yang dikirim"*
* **Respons / Bantuan AI:**
  AI menjelaskan bahwa `bart-large-cnn` hanya dilatih dengan teks bahasa Inggris, lalu menyarankan model multibahasa `csebuetnlp/mT5_multilingual_XLSum` dan memecah teks PDF menjadi beberapa bagian sebelum dirangkum.
* **Verifikasi & Modifikasi yang Dilakukan:**
  Saya menjalankan aplikasi dengan PDF modul jaringan dan memeriksa hasilnya. Rangkuman sudah berbahasa Indonesia, tetapi saya menemukan kualitasnya masih terbatas: ada kalimat bergaya berita yang tidak ada di PDF dan karakter asing yang menyelip. Temuan ini saya catat sebagai kendala di logbook.

### Interaksi 3: Merapikan Tampilan dan Dokumentasi
* **Prompt yang ditulis:**
  > *"mari kita lakukan pengrapihan tampilan"* dan *"apakah ini sudah rapi dan selesai??"*
* **Respons / Bantuan AI:**
  AI menjelaskan bahwa kotak putih kosong muncul karena `<div>` dibuka dan ditutup di perintah Streamlit yang berbeda, lalu menyarankan `st.container(key=...)` dan menunjukkan satu kurung `}` di CSS yang hilang.
* **Verifikasi & Modifikasi yang Dilakukan:**
  Saya mengubah kode sesuai saran, menyimpan, lalu memeriksa tampilan di browser sampai kotak kosong hilang dan kartu hasil tampil rapi.

---

## 3. Bagian yang Dikerjakan Sendiri vs Dibantu AI
* **Dikerjakan & Dimodifikasi Sendiri:**
  * Desain tampilan antarmuka (UI) aplikasi Streamlit, termasuk CSS gradasi pink-biru dan kartu.
  * Logika unggah file PDF dan ekstraksi teks dengan `pypdf`, serta penataan tombol interaktif.
  * Pembuatan `README.md`, pengujian aplikasi di terminal dan browser, serta *commit* bertahap ke GitHub.
* **Dibantu AI:**
  * Analisis penyebab *error* dan perbaikan pemuatan model.
  * Kerangka kode `load_model()` dan fungsi merangkum (`summarize`), serta pemilihan model mT5.
  * Saran perbaikan tampilan kartu, penyusunan `.gitignore`, `requirements.txt`, dan kerangka `AI_LOG.md`.

---

## 4. Pelajaran yang Didapat
Melalui diskusi dengan AI, saya belajar bahwa pesan *error* tidak selalu menunjukkan penyebab sebenarnya (seperti versi library yang tidak cocok), dan bahwa model AI punya keterbatasan bahasa dan jenis teks. Saya juga belajar bahwa kode dari AI tidak bisa langsung dipercaya: harus dijalankan, diuji, dibaca pesan errornya, lalu dipahami sebelum dipakai