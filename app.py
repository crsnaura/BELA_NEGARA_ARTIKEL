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
# HEADER / JUDUL
# ================================
st.markdown(
    """
    <h1 style='text-align: center;'>
        IMPLEMENTASI NILAI-NILAI BELA NEGARA<br>
        DALAM KEILMUAN SAINS DATA
    </h1>
    <h4 style='text-align: center; color: grey;'>
        Mahasiswa Sains Data sebagai Talenta Digital Berkarakter
    </h4>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ================================
# PENDAHULUAN
# ================================
st.markdown("## 📌 Pendahuluan")
st.write(
    "Perkembangan teknologi digital menjadikan data sebagai aset strategis bangsa. "
    "Mahasiswa sains data tidak hanya dituntut memiliki kemampuan teknis, tetapi juga "
    "kesadaran bela negara melalui pemanfaatan data yang beretika, aman, dan bermanfaat "
    "bagi kepentingan nasional."
)

st.markdown("---")

# ================================
# ISI UTAMA: NILAI BELA NEGARA
# ================================
st.markdown("## 🧩 Implementasi Nilai Bela Negara dalam Sains Data")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("### ❤️ Cinta Tanah Air")
    st.write(
        "Pemanfaatan analisis data dan teknologi untuk menyelesaikan masalah nasional "
        "serta menjaga kedaulatan dan keamanan data negara."
    )

with col2:
    st.markdown("### 🏛️ Kesadaran Berbangsa")
    st.write(
        "Penerapan etika, keadilan, dan transparansi dalam algoritma serta kontribusi "
        "dalam literasi digital untuk mencegah hoaks dan disinformasi."
    )

with col3:
    st.markdown("### ⏱️ Disiplin & Tanggung Jawab")
    st.write(
        "Pengolahan data yang akurat, jujur, dan dapat dipertanggungjawabkan, serta "
        "perlindungan data pribadi dan keamanan sistem informasi."
    )

with col4:
    st.markdown("### 🤝 Rela Berkorban")
    st.write(
        "Kesediaan berkontribusi melalui relawan data, dukungan terhadap UMKM, "
        "dan pengembangan solusi berbasis data bagi masyarakat."
    )

with col5:
    st.markdown("### 🛡️ Ketahanan Nasional")
    st.write(
        "Peran sains data dalam memperkuat ketahanan nasional melalui cybersecurity, "
        "deteksi ancaman digital, dan pengambilan keputusan strategis berbasis data."
    )

st.markdown("---")

# ================================
# PENUTUP / KESIMPULAN
# ================================
st.markdown("## 🎯 Penutup")
st.write(
    "Bela negara di era digital tidak hanya diwujudkan secara fisik, tetapi juga melalui "
    "keahlian, etika, dan profesionalisme di bidang teknologi. Mahasiswa sains data "
    "memiliki peran strategis sebagai pilar ketahanan nasional berbasis data dan inovasi."
)

st.markdown("---")

# ================================
# FOOTER
# ================================
st.markdown(
    """
    <p style='text-align: center; color: grey;'>
    © 2025 | Mahasiswa Sains Data UPN \"Veteran\" Jawa Timur<br>
    Bela Negara melalui Keilmuan dan Teknologi
    </p>
    """,
    unsafe_allow_html=True
)
