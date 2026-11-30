import streamlit as st
from pypdf import PdfReader

# Konfigurasi halaman web
st.set_page_config(page_title="Smart Reader - AI Summarizer", page_icon="✨", layout="centered")

# Desain Tampilan dengan CSS (Gradasi Pink Muda ke Biru Muda)
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffdde1 0%, #ee9ca7 50%, #a1c4fd 100%);
        background-attachment: fixed;
    }
    .main-header {
        color: #2c3e50;
        text-align: center;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Judul Aplikasi
st.markdown("<h1 class='main-header'>✨ Smart Reader ✨</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #34495e;'>Asisten pintar berbasis AI untuk merangkum dokumen dan materi pelajaran PDF dengan cepat.</p>", unsafe_allow_html=True)
# Membuat wadah (Card) untuk unggah file PDF
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("📂 Unggah Dokumen PDF")
uploaded_file = st.file_uploader("Pilih file PDF yang ingin dirangkum", type=["pdf"])
st.markdown("</div>", unsafe_allow_html=True)

# Jika file PDF sudah diunggah oleh pengguna
if uploaded_file is not None:
    # Membaca isi file PDF menggunakan pypdf
    reader = PdfReader(uploaded_file)
    extracted_text = ""
    
    # Menggabungkan teks dari setiap halaman PDF
    for page in reader.pages:
        text = page.extract_text()
        if text:
            extracted_text += text + "\n"
            
    st.success(f"Berhasil membaca dokumen! Total karakter teks: {len(extracted_text)}")
    
    # Menampilkan pratinjau teks (opsional)
    with st.expander("Lihat Pratinjau Teks Ekstraksi"):
        st.write(extracted_text[:1000] + "...") # Menampilkan 1000 karakter pertama
        
st.markdown("</div>", unsafe_allow_html=True)

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained("facebook/bart-large-cnn")
    model = AutoModelForSeq2SeqLM.from_pretrained("facebook/bart-large-cnn")
    return tokenizer, model

tokenizer, model = load_model()

def summarize(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=1024)
    with torch.no_grad():
        ids = model.generate(**inputs, max_length=150, min_length=50, do_sample=False)
    return tokenizer.decode(ids[0], skip_special_tokens=True)


# Jika teks PDF berhasil diekstrak, tampilkan tombol untuk merangkum
if uploaded_file is not None and 'extracted_text' in locals():
    if st.button("🚀 Mulai Rangkum Dokumen dengan AI"):
        with st.spinner("AI sedang membaca dan merangkum dokumen... Mohon tunggu sebentar."):
            # Mengambil sebagian teks (misal 3000 karakter pertama agar optimal)
            text_to_summarize = extracted_text[:3000]

            # Menjalankan model AI summarizer
            summary_text = summarize(text_to_summarize)

            # Menyimpan hasil rangkuman di session state
            st.session_state['summary'] = summary_text

# Menampilkan hasil rangkuman jika sudah ada
if 'summary' in st.session_state:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("✨ Hasil Rangkuman AI")
    st.write(st.session_state['summary'])
    st.markdown("</div>", unsafe_allow_html=True)
