import streamlit as st
from PIL import Image
import streamlit.components.v1 as components

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Bintang Gosal | Portfolio",
    page_icon="📊",
    layout="wide"
)

# --- FUNGSI UNTUK MEMUAT CSS ---
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --- ASET ---
img_profile = Image.open("profil.jpg") # Ganti dengan nama file foto Anda
CV_PDF = "CV_Bintang Fridel Putra.pdf" # Ganti dengan nama file CV Anda

# --- FUNGSI DOWNLOAD CV ---
with open(CV_PDF, "rb") as pdf_file:
    PDFbyte = pdf_file.read()

# --- BAGIAN HEADER & PROFIL ---
with st.container():
    col1, col2 = st.columns([1, 2]) # Membagi layout: 1 untuk gambar, 2 untuk teks
    with col1:
        st.image(img_profile, width=230)

    with col2:
        st.title("Bintang Fridel Putra Gosal")
        st.subheader("Mahasiswa Ekonomi Pembangunan | Antusias Strategi Pemasaran Berbasis Data")
        st.write("""
        Mahasiswa proaktif semester 3 dengan minat kuat di bidang strategi pemasaran berbasis data. 
        Familier dalam mengolah dan menganalisis data untuk menemukan wawasan menggunakan Microsoft Excel, 
        Python, dan platform visualisasi seperti Tableau.
        """)
        st.download_button(
            label="📄 Unduh CV Saya",
            data=PDFbyte,
            file_name=CV_PDF,
            mime="application/octet-stream",
        )
        st.write("📫 bintggosal@gmail.com | 🔗 [LinkedIn](https://www.linkedin.com/in/bintang-fridel-putra-75ab8134a/)")


# --- PENDIDIKAN ---
with st.container():
    st.write("---")
    st.header("Pendidikan")
    st.write(
        """
- **UPN “Veteran” Yogyakarta** | Ekonomi Pembangunan (2024 - Sekarang)
  - *IPK Terakhir: 3.70 / 4.00*
- **SMAK Ora et Labora BSD** | MIPA (2021 – 2024)
"""
    )

# --- KEAHLIAN & KOMPETENSI ---
with st.container():
    st.write("---")
    st.header("Keahlian & Kompetensi")
    st.write("##") # Memberi spasi
    
    skills_col1, skills_col2, skills_col3 = st.columns(3)

    with skills_col1:
        st.subheader("Analisis Data & Teknis")
        st.write(
            """
            - **Visualisasi Data:** Tableau
            - **Analisis Data:** Python (Pandas)
            - **Spreadsheet Lanjutan:** Excel (Pivot Tables, VLOOKUP)
            - **Database:** SQL (Fundamental)
            - **Desain Grafis:** Canva
            """
        )

    with skills_col2:
        st.subheader("Strategi & Pemasaran")
        st.write(
            """
            - Wawasan Berbasis Data (Data-driven Insights)
            - Pengambilan Keputusan Berbasis Data
            - Riset Pasar (Fundamental)
            """
        )

    with skills_col3:
        st.subheader("Soft Skills")
        st.write(
            """
            - Komunikasi Efektif (Verbal & Visual)
            - Penyelesaian Masalah (Problem Solving)
            - Kemampuan Beradaptasi
            - Kerja Tim
            """
        )

# PROYEK PERTAMA
with st.container():
    st.write("---")
    st.header("Proyek Unggulan")
    st.write("##")
    
    # Kolom untuk gambar dan teks
    image_col, text_col = st.columns((1, 2))
    
    with image_col:
        # Anda bisa ganti dengan gambar grafik VIX vs S&P 500 dari analisis Anda
        st.image("grafik_proyek.png")
        st.info("💡 Proyek ini menganalisis data historis pasar saham AS selama 25 tahun.")

    with text_col:
        st.subheader("Analisis Dampak Krisis Ekonomi pada Indeks Saham AS & Volatilitas (VIX)")
        st.write(
            """
            Menganalisis hubungan antara peristiwa ekonomi penting selama 25 tahun terakhir 
            dengan 3 indeks utama AS (S&P 500, NASDAQ, Dow Jones) dan Indeks Volatilitas (VIX).
            """
        )
        st.markdown(
            """
            - **Tools:** Python (Pandas, Matplotlib), Analisis Data Historis.
            - **Fokus Analisis:** Mengkaji 3 krisis besar (Dot-Com Bubble, Krisis Finansial 2008, dan Pandemi COVID-19) untuk mengidentifikasi pola pasar yang konsisten.
            - **Temuan Utama:** Terbukti adanya **hubungan terbalik (inverse relationship) yang kuat** antara harga indeks pasar dan VIX. Setiap kali indeks utama turun drastis akibat krisis, VIX melonjak tajam, mengonfirmasi perannya sebagai "Indeks Ketakutan" pasar.
            
            🔗 **[Lihat Aplikasi Live](https://epxuctrdppsiespqsqsfae.streamlit.app/)**
            """
        )

st.header("Dashboard Interaktif: Analisis Penjualan Video Game")
st.write(
    """
    Dashboard ini dibuat menggunakan Tableau untuk menganalisis tren industri video game selama 40 tahun. 
    Silakan klik tautan di bawah ini untuk melihat dan berinteraksi dengan dashboard secara penuh di Tableau Public.
    """
)

# Ganti URL di bawah ini dengan LINK ke dashboard Tableau Public Anda
tableau_url = "https://public.tableau.com/views/AnalisisPenjualanVideoGame_17591960504990/Dashboard1?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link"

# Menggunakan markdown untuk membuat tombol/tautan yang menarik
st.markdown(
    f"""
    <a href="{tableau_url}" target="_blank" style="display: inline-block; padding: 12px 20px; background-color: #007BFF; color: white; text-align: center; text-decoration: none; font-size: 16px; border-radius: 5px;">
        🚀 Lihat Dashboard Interaktif
    </a>
    """,
    unsafe_allow_html=True
)

# --- SERTIFIKAT & PROYEK ---
with st.container():
    st.write("---")
    st.header("Sertifikat & Pembelajaran")
    st.write("##")
    
    cert_col1, cert_col2 = st.columns(2)
    with cert_col1:
        st.subheader("Google Data Analytics Professional Certificate")
        st.write(
            """
            *Coursera, 2024*
            
            Sertifikasi 8-kursus yang mencakup pengumpulan, pembersihan, analisis, 
            dan visualisasi data menggunakan Spreadsheets, SQL, R, dan Tableau.
            """
        )
    with cert_col2:
        st.subheader("Supervised Machine Learning: Regression and Classification")
        st.write(
            """
            *DeepLearning.AI, Stanford Online | Coursera, 2025*
            
            Mendalami model machine learning untuk regresi dan klasifikasi, termasuk 
            pembangunan model dan praktik terbaik dalam rekayasa machine learning.
            """
        )