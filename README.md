#Smart Reader\nAplikasi AI untuk merangkum dokumen PDF secara otomatis.

# ✨ Smart Reader - AI PDF Summarizer

Aplikasi web berbasis Python dan Streamlit yang memanfaatkan kecerdasan buatan (AI) untuk mengekstrak dan merangkum dokumen atau materi pelajaran berformat PDF secara cepat dan otomatis.

---

## 🚀 Fitur Utama
1. **Unggah Dokumen PDF:** Mendukung unggah file PDF langsung melalui antarmuka web yang interaktif.
2. **Ekstraksi Teks Otomatis:** Membaca isi teks dari seluruh halaman PDF menggunakan library `pypdf` beserta pratinjau teks hasil ekstraksi dan jumlah total karakter.
3. **Perangkum Berbasis AI Multibahasa:** Menggunakan model NLP `csebuetnlp/mT5_multilingual_XLSum` dari Hugging Face untuk menghasilkan rangkuman yang sesuai dengan bahasa dokumen (termasuk Bahasa Indonesia).
4. **Pemecahan Teks (*Chunking*) & Cache Model:** Memecah dokumen panjang menjadi beberapa bagian agar efisien diproses, serta menyimpan model di memori (`@st.cache_resource`) agar proses berikutnya lebih cepat.
5. **Antarmuka Modern:** Tampilan bersih berbasis kartu (*card layout*) dengan gradasi warna lembut.

---

## 🛠️ Cara Menjalankan Aplikasi

1. **Clone repository ini:**
   ```bash
   git clone [https://github.com/daffaadli/proyek_program.git](https://github.com/daffaadli/proyek_program.git)
   cd proyek_program