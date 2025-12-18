import streamlit as st

# ================================
# KONFIGURASI HALAMAN
# ================================
st.set_page_config(
    page_title="Bela Negara & Sains Data",
    page_icon="🇮🇩",
    layout="wide"
)

# ================================
# HEADER
# ================================
st.markdown(
    """
    <h1 style='text-align: center;'>IMPLEMENTASI NILAI-NILAI BELA NEGARA<br>DALAM KEILMUAN DAN KEAHLIAN MAHASISWA SAINS DATA</h1>
    <p style='text-align: center; color: grey; font-size:18px;'>
    (Implementation of National Defense Values in the Scientific Discipline and Professional Competencies of Data Science Students)
    Universitas Pembangunan Nasional (UPN) “Veteran” Jawa Timur
    Carissa Naura Rajwa
    email: 24083010063@student.upnjatim.ac.id
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ================================
# BAGIAN ARTIKEL 1
# ================================
col1, col2 = st.columns([1, 1.2])

with col1:
    st.image("images/digital_data.jpg", caption="Data sebagai aset strategis bangsa", use_container_width=True)

with col2:
    st.markdown("### Data, Teknologi, dan Bela Negara")
    st.write(
        "Perkembangan teknologi digital telah menjadikan data sebagai sumber daya strategis "
        "yang berperan penting dalam berbagai sektor kehidupan, mulai dari pemerintahan, "
        "ekonomi, hingga keamanan nasional. Di tengah kondisi tersebut, bela negara tidak "
        "lagi dimaknai semata-mata sebagai pertahanan fisik, tetapi juga mencakup upaya menjaga "
        "ruang digital, keamanan data, serta pemanfaatan teknologi secara bertanggung jawab. "
        "Mahasiswa sains data memiliki posisi strategis sebagai calon profesional yang akan "
        "mengelola, menganalisis, dan memanfaatkan data untuk kepentingan bangsa."
    )

st.markdown("---")

# ================================
# BAGIAN ARTIKEL 2
# ================================
col3, col4 = st.columns([1.2, 1])

with col3:
    st.markdown("### Cinta Tanah Air dan Etika Teknologi")
    st.write(
        "Nilai cinta tanah air dalam bidang sains data tercermin melalui pemanfaatan ilmu "
        "dan teknologi untuk menyelesaikan permasalahan nasional, seperti kesehatan publik, "
        "ketahanan pangan, transportasi, dan pendidikan. Selain itu, kesadaran akan etika "
        "teknologi menjadi hal yang sangat penting, mengingat algoritma dan analisis data "
        "dapat memengaruhi kebijakan, opini publik, serta stabilitas sosial. Oleh karena itu, "
        "mahasiswa sains data dituntut untuk mengembangkan sistem yang adil, transparan, dan "
        "tidak diskriminatif sebagai bentuk bela negara di era digital."
    )

with col4:
    st.image("images/ethics_ai.jpg", caption="Etika dan keadilan dalam teknologi", use_container_width=True)

st.markdown("---")

# ================================
# BAGIAN ARTIKEL 3
# ================================
col5, col6 = st.columns([1, 1.2])

with col5:
    st.image("images/cyber_security.jpg", caption="Keamanan data dan ketahanan digital", use_container_width=True)

with col6:
    st.markdown("### Disiplin, Tanggung Jawab, dan Ketahanan Digital")
    st.write(
        "Pengelolaan data yang baik menuntut kedisiplinan, ketelitian, dan rasa tanggung jawab "
        "yang tinggi. Kesalahan dalam pengolahan data dapat berdampak luas terhadap pengambilan "
        "keputusan publik. Selain itu, ancaman serangan siber dan kebocoran data menjadikan "
        "keamanan informasi sebagai bagian penting dari ketahanan nasional. Dengan memahami "
        "prinsip keamanan data dan perlindungan data pribadi, mahasiswa sains data turut "
        "berkontribusi dalam menjaga kedaulatan digital Indonesia."
    )

st.markdown("---")

# ================================
# BAGIAN ARTIKEL 4
# ================================
st.markdown("### Kontribusi Keilmuan untuk Bangsa")
st.write(
    "Melalui keahlian sains data, mahasiswa dapat berkontribusi secara nyata bagi masyarakat "
    "dan negara, seperti menjadi relawan data, membantu digitalisasi UMKM, mengembangkan "
    "dashboard publik, serta mendukung pengambilan keputusan berbasis data di sektor strategis. "
    "Kontribusi tersebut merupakan wujud bela negara yang relevan dengan tantangan zaman, "
    "di mana penguasaan teknologi dan integritas profesional menjadi kunci utama."
)

st.markdown("---")

# ================================
# FOOTER
# ================================
st.markdown(
    """
    <p style='text-align: center; color: grey;'>
    © 2025 | Mahasiswa Sains Data UPN "Veteran" Jawa Timur<br>
    Dashboard Artikel – Bela Negara di Era Digital
    </p>
    """,
    unsafe_allow_html=True
)
