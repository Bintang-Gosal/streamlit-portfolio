import streamlit as st
from PIL import Image
import streamlit.components.v1 as components

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Bintang Gosal | Portfolio",
    page_icon="👋",  # Ganti ikon agar lebih personal
    layout="wide"
)
# --- ASET ---
try:
    img_profile = Image.open("profil.jpg") # Pastikan nama file benar
except FileNotFoundError:
    st.error("File 'profil.jpg' tidak ditemukan.")
    img_profile = None # Agar tidak error

CV_PDF = "CV_Bintang Fridel Putra.pdf" # Pastikan ini nama file PDF Anda

# --- FUNGSI DOWNLOAD CV ---
try:
    with open(CV_PDF, "rb") as pdf_file:
        PDFbyte = pdf_file.read()
except FileNotFoundError:
    st.error(f"File CV '{CV_PDF}' tidak ditemukan.")
    PDFbyte = None

# --- BAGIAN HEADER & PERKENALAN ---
with st.container():
    col1, col2 = st.columns([1, 2]) 
     
    with col1:
        if img_profile:
            st.image(img_profile, width=230)

    with col2:
        st.title("Bintang Fridel Putra Gosal")
        
        # <-- DIUBAH: Dibuat lebih naratif
        st.subheader("Menjembatani Ekonomi dan Data untuk Strategi Pemasaran Cerdas")
        st.write(
            """
Selamat datang! Saya adalah mahasiswa Ekonomi Pembangunan semester 3 yang bersemangat dalam menggali wawasan strategis dari data.
Saya percaya bahwa setiap keputusan harus didukung oleh bukti yang kuat (*data-driven*).
Saya telah mengasah keterampilan inti analisis data—mulai dari **Excel**, **SQL**, **Python (Pandas)** yang dapat ditindaklanjuti di berbagai konteks.
            """
        )
        
        if PDFbyte:
            st.download_button(
                label="📄 Lihat CV Formal Saya", # <-- DIUBAH: Kata-katanya
                data=PDFbyte,
                file_name=CV_PDF,
                mime="application/octet-stream",
            )
            
        # <-- DIUBAH: Link LinkedIn dari CV
        st.write("📫 bintggosal@gmail.com | 🔗 [LinkedIn](https://linkedin.com/in/bintang-fridel-putra)")


# --- PENDIDIKAN ---
with st.container():
    st.write("---")
    st.header("Latar Belakang Pendidikan")
    st.write(
        """
- **UPN “Veteran” Yogyakarta** | Ekonomi Pembangunan (2024 - Sekarang) 
  - *Mahasiswa Aktif Semester 3, IPK 3.70 / 4.00* - **SMAK OEL Tangerang Selatan** | MIPA (Lulus 2024) 
"""
    )

# --- KEAHLIAN & KOMPETENSI ---
with st.container():
    st.write("---")
    st.header("Toolkit & Keahlian Saya 🛠️")
    st.write("##") 
    
    skills_col1, skills_col2, skills_col3 = st.columns(3)

    with skills_col1:
        # <-- DIUBAH: Judul dan deskripsi
        st.subheader("Tech Stack & Analisis")
        st.write(
            """
            - **Python (Pandas):** Membersihkan & menganalisis data .
            - **SQL:** Kueri data fundamental dari database .
            - **Tableau & Excel:** Visualisasi data & dashboard .
            - **Excel Lanjutan:** Pivot Tables & VLOOKUP .
            - **Canva:** Desain visual pendukung .
            """
        )

    with skills_col2:
        # <-- DIUBAH: Judul dan deskripsi
        st.subheader("Pendekatan Strategis")
        st.write(
            """
            - **Data-driven Insights:** Menerjemahkan data mentah menjadi wawasan bisnis .
            - **Decision Making:** Menggunakan bukti data untuk mendukung keputusan strategis .
            - **Marketing Fundamentals:** Memahami dasar-dasar komunikasi pemasaran.
            """
        )

    with skills_col3:
        # <-- DIUBAH: Judul dan deskripsi
        st.subheader("Keterampilan Interpersonal")
        st.write(
            """
            - **Komunikasi Efektif:** Mampu mempresentasikan temuan data secara jelas dan persuasif .
            - **Problem Solving:** Terbiasa memecah masalah kompleks menjadi langkah-langkah taktis .
            """
        )

# --- BARU: PENGALAMAN KEPANITIAAN ---
# Bagian ini baru ditambahkan dari CV 
with st.container():
    st.write("---")
    st.header("Pengalaman Organisasi & Kepanitiaan")
    st.write("##")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Panitia Ospek Jurusan (Divisi Keamanan)")
        st.write("*2025*") 
        st.write(
            """
            Bertanggung jawab mengelola alur dan memastikan ketertiban serta keamanan 
            selama rangkaian acara Pengenalan Lingkungan Kampus Jurusan.
            """
        )
        
        # --- KODE TAMBAHAN UNTUK FOTO 1 ---
        try:
            # Pastikan nama file "foto1.jpg" sudah benar (atau .png)
            img_panitia = Image.open("foto2.jpeg") 
            st.image(img_panitia, caption="Dokumentasi Panitia Ospek Jurusan")
        except FileNotFoundError:
            # Pesan ini akan muncul jika gambar tidak ditemukan
            st.info("💡 Gambar 'foto2.jpeg' belum ditambahkan.")
        # --- AKHIR KODE TAMBAHAN ---
        
    with col2:
        st.subheader("Master of Ceremony (MC) Bakti Sosial")
        st.write("*Panti Asuhan Al Wahab Sinar Melati*") 
        st.write(
            """
            Memandu jalannya acara bakti sosial dari awal hingga akhir, 
            menjaga antusiasme audiens, dan memastikan acara berjalan lancar.
            """
        )
        
        # --- KODE TAMBAHAN UNTUK FOTO 2 ---
        try:
            # Pastikan nama file "foto2.jpg" sudah benar (atau .png) 
            img_mc = Image.open("foto1.jpeg") 
            st.image(img_mc, caption="Dokumentasi MC Bakti Sosial")
        except FileNotFoundError:
            # Pesan ini akan muncul jika gambar tidak ditemukan
            st.info("💡 Gambar 'foto1.jpeg' belum ditambahkan.")
        # --- AKHIR KODE TAMBAHAN ---


# --- PROYEK UNGGULAN ---
# Bagian ini sudah bagus dari kode Anda sebelumnya, tidak perlu banyak diubah
# karena ini adalah deskripsi proyek, bukan deskripsi diri.
with st.container():
    st.write("---")
    st.header("Proyek Unggulan 🚀")
    st.write("##")
    
    # --- Proyek 1: Analisis Krisis Ekonomi ---
    st.subheader("Analisis Dampak Krisis Ekonomi pada Indeks Saham AS & Volatilitas (VIX)")
    image_col, text_col = st.columns((1, 2))
    with image_col:
        try:
            st.image("grafik_proyek.png") # Pastikan file ini ada
            st.info("💡 Proyek ini menganalisis data historis pasar saham AS selama 25 tahun.")
        except FileNotFoundError:
            st.error("Gambar 'grafik_proyek.png' tidak ditemukan.")

    with text_col:
        st.write(
            """
            Menganalisis hubungan antara peristiwa ekonomi penting selama 25 tahun terakhir 
            dengan 3 indeks utama AS (S&P 500, NASDAQ, Dow Jones) dan Indeks Volatilitas (VIX).
            """
        )
        st.markdown(
            """
            - **Tools:** Python (Pandas, Matplotlib), Analisis Data Historis.
            - **Fokus Analisis:** Mengkaji 3 krisis besar (Dot-Com Bubble, Krisis Finansial 2008, dan Pandemi COVID-19).
            - **Temuan Utama:** Terbukti adanya **hubungan terbalik yang kuat** antara harga indeks pasar dan VIX. 
            
            🔗 **[Lihat Aplikasi Live](https://epxuctrdppsiespqsqsfae.streamlit.app/)**
            """
        )

    st.write("##") # Spasi

# --- SERTIFIKAT & PEMBELAJARAN ---
with st.container():
    st.write("---")
    st.header("Sertifikasi & Pembelajaran Berkelanjutan")
    st.write("##")
    
    # <-- DIUBAH: Menjadi 3 kolom untuk 3 sertifikat
    cert_col1, cert_col2, cert_col3 = st.columns(3)
    
    with cert_col1:
        st.subheader("Google Data Analytics Professional Certificate")
        st.write("*Coursera, 2024*") 
        # <-- DIUBAH: Dibuat lebih deskriptif
        st.write(
            """
            Program 8-kursus intensif yang mengasah *full-stack* alur kerja analis data: 
            mulai dari pengumpulan, pembersihan, analisis, hingga visualisasi (SQL, Tableau, Spreadsheets) .
            """
        )
        
    with cert_col2:
        st.subheader("Supervised Machine Learning: Regression & Classification")
        st.write("*DeepLearning.AI, 2025*") 
        # <-- DIUBAH: Dibuat lebih deskriptif
        st.write(
            """
            Mendalami pembangunan model prediktif (regresi & klasifikasi) 
            dan fundamental machine learning menggunakan Python dan Linear Programming .
            """
        )

    with cert_col3:
        # <-- BARU: Menambahkan sertifikat IBM dari CV
        st.subheader("Data Classification and Summarization Using IBM Granite")
        st.write("*IBM, 2025*") 
        st.write(
            """
            Fokus pada teknik klasifikasi dan peringkasan data, serta 
            bagaimana memanfaatkan AI untuk meningkatkan produktivitas analisis data .
            """
        )