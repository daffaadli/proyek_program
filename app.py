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

import re
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "csebuetnlp/mT5_multilingual_XLSum"

@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, use_fast=False)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    return tokenizer, model

tokenizer, model = load_model()

def clean_text(text):
    return re.sub(r"\s+", " ", text.strip())

def summarize_chunk(text):
    inputs = tokenizer(clean_text(text), return_tensors="pt", truncation=True, max_length=512)
    with torch.no_grad():
        ids = model.generate(
            **inputs,
            max_length=100,
            min_length=20,
            num_beams=4,
            no_repeat_ngram_size=2,
        )
    return tokenizer.decode(ids[0], skip_special_tokens=True)

def summarize(text, chunk_size=1500, max_chunks=4):
    text = clean_text(text)
    chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)][:max_chunks]
    return " ".join(summarize_chunk(c) for c in chunks)

# Jika teks PDF berhasil diekstrak, tampilkan tombol untuk merangkum
if uploaded_file is not None and 'extracted_text' in locals():
    if st.button("🚀 Mulai Rangkum Dokumen dengan AI"):
        with st.spinner("AI sedang membaca dan merangkum dokumen... Mohon tunggu sebentar."):

            # Menjalankan model AI summarizer
            summary_text = summarize(extracted_text)

            # Menyimpan hasil rangkuman di session state
            st.session_state['summary'] = summary_text

# Menampilkan hasil rangkuman jika sudah ada
if 'summary' in st.session_state:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("✨ Hasil Rangkuman AI")
    st.write(st.session_state['summary'])
    st.markdown("</div>", unsafe_allow_html=True)
