import streamlit as st
from engine import ChatEngine

# ── Konfigurasi Halaman (Harus diletakkan paling atas) ───────────────────────
st.set_page_config(
    page_title="Siaga Bencana Bot", 
    page_icon="🆘", 
    layout="centered",
    initial_sidebar_state="expanded" 
)

# ── CSS Custom (Desain Modern, Premium, & Sidebar Fix) ───────────────────────
st.markdown("""
<style>
    /* Menyembunyikan tombol "Deploy" dan Hamburger Menu, TAPI membiarkan tombol Sidebar (>) */
    [data-testid="stAppDeployButton"] {display: none;}
    [data-testid="stHamburger"] {display: none;}
    header {background-color: transparent;} 
    footer {visibility: hidden;}
    
    /* Warna background utama yang lebih elegan */
    .stApp { 
        background-color: #f4f6f9; 
        font-family: 'Inter', sans-serif;
    }
    
    /* Desain Header Utama */
    .main-title {
        text-align: center;
        font-weight: 900;
        color: #1e293b;
        font-size: 2.8rem;
        margin-bottom: 0px;
        padding-bottom: 0px;
    }
    .sub-title {
        text-align: center;
        color: #64748b;
        font-size: 1.1rem;
        font-weight: 500;
        margin-bottom: 30px;
    }
    
    /* Desain Sidebar */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
    /* Kotak Darurat Merah di Sidebar */
    .darurat-box {
        background: linear-gradient(135deg, #ef4444, #b91c1c);
        color: white;
        padding: 16px;
        border-radius: 14px;
        text-align: center;
        font-weight: 800;
        font-size: 18px;
        margin-bottom: 15px;
        box-shadow: 0 4px 10px rgba(220, 38, 38, 0.3);
        letter-spacing: 1px;
    }
    
    /* Kotak Kontak Putih Bersih (Diperbaiki dengan Flexbox agar sejajar) */
    .kontak-box {
        background-color: #f8fafc;
        color: #334155;
        padding: 18px;
        border-radius: 14px;
        font-size: 15px;
        border: 1px solid #e2e8f0;
    }
    .kontak-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
    }
    .kontak-item:last-child {
        margin-bottom: 0;
    }
    .kontak-item b {
        color: #dc2626; 
        font-size: 14px;
        background: #fee2e2;
        padding: 4px 10px;
        border-radius: 6px;
        white-space: nowrap; 
    }
    
    /* Tombol Menu (Lebih interaktif dan membulat) */
    div.stButton > button {
        border-radius: 12px;
        font-weight: 600;
        border: 1px solid #cbd5e1;
        background-color: #ffffff;
        color: #334155;
        padding: 10px 0px;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }
    div.stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.08);
        border-color: #94a3b8;
        color: #0f172a;
    }
    
    /* Tombol Darurat Utama (Primary) */
    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #ef4444, #dc2626);
        color: white;
        border: none;
    }
    div.stButton > button[kind="primary"]:hover {
        box-shadow: 0 6px 15px rgba(239, 68, 68, 0.4);
        border-color: transparent;
    }
</style>
""", unsafe_allow_html=True)

# ── Header Utama ─────────────────────────────────────────────────────────────
st.markdown("<h1 class='main-title'>🆘 SIAGA BENCANA BOT</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Asisten Cepat Tanggap & Keselamatan Darurat</p>", unsafe_allow_html=True)
st.divider()

# ── Session State ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "engine" not in st.session_state:
    st.session_state.engine = ChatEngine()

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="darurat-box">🚨 PANGGILAN DARURAT</div>', unsafe_allow_html=True)
    st.markdown("""
<div class="kontak-box">
    <div class="kontak-item"><span>📞 BNPB</span> <b>117</b></div>
    <div class="kontak-item"><span>🚁 Basarnas</span> <b>115</b></div>
    <div class="kontak-item"><span>🚑 Ambulans</span> <b>118 / 119</b></div>
    <div class="kontak-item"><span>🚒 Pemadam</span> <b>113</b></div>
    <div class="kontak-item"><span>🚓 Polisi</span> <b>110</b></div>
    <div class="kontak-item"><span>🧠 Konseling</span> <b>119 ext 8</b></div>
</div>
""", unsafe_allow_html=True)

    st.divider()
    st.markdown("💡 **Panduan Kata Kunci:**")
    st.info(
        "Ketik **'Info Gempa'** untuk belajar teori.\n\n"
        "Ketik **'Saat Gempa'** untuk panduan darurat.\n\n"
        "Ketik **'Setelah Gempa'** untuk panduan pasca bencana."
    )
    st.divider()
    
    if st.button("🔄 Bersihkan Obrolan", use_container_width=True):
        st.session_state.messages = []
        st.session_state.engine.reset()
        st.rerun()

# ── Layar Utama (Quick Reply Buttons) ────────────────────────────────────────
if not st.session_state.messages:
    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(
            "Halo! Saya **Siaga Bencana Bot** siap membantu Anda. 🤝\n\n"
            "Dalam keadaan darurat, tetap tenang dan pilih jenis bantuan yang Anda butuhkan di bawah ini, atau ketik langsung pertanyaan Anda."
        )

    st.write("") # Spacing
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🆘 DARURAT!", use_container_width=True, type="primary"):
            st.session_state._quick = "darurat"
            st.rerun()
        if st.button("🏚️ Gempa Bumi", use_container_width=True):
            st.session_state._quick = "saat gempa"
            st.rerun()
        if st.button("🌊 Banjir", use_container_width=True):
            st.session_state._quick = "saat banjir"
            st.rerun()
        # Penambahan Tsunami
        if st.button("🌊 Tsunami", use_container_width=True):
            st.session_state._quick = "saat tsunami"
            st.rerun()

    with col2:
        if st.button("🔥 Kebakaran", use_container_width=True):
            st.session_state._quick = "saat kebakaran"
            st.rerun()
        if st.button("🌋 Gunung Api", use_container_width=True):
            st.session_state._quick = "saat erupsi"
            st.rerun()
        if st.button("🏃‍♂️ Evakuasi", use_container_width=True):
            st.session_state._quick = "evakuasi"
            st.rerun()
        # Penambahan Logistik agar seimbang
        if st.button("📦 Logistik", use_container_width=True):
            st.session_state._quick = "logistik"
            st.rerun()

    with col3:
        if st.button("🚑 P3K Medis", use_container_width=True):
            st.session_state._quick = "pertolongan"
            st.rerun()
        if st.button("🎒 Tas Siaga", use_container_width=True):
            st.session_state._quick = "tas siaga"
            st.rerun()
        if st.button("⛈️ Info Cuaca", use_container_width=True):
            st.session_state._quick = "cuaca"
            st.rerun()
        # Penambahan Psikososial agar seimbang
        if st.button("🧠 Psikososial", use_container_width=True):
            st.session_state._quick = "trauma"
            st.rerun()

# ── Proses Quick Reply ────────────────────────────────────────────────────────
if st.session_state.get("_quick"):
    prompt = st.session_state.pop("_quick")
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.messages.append({"role": "assistant", "content": st.session_state.engine.get_response(prompt)})
    st.rerun()

# ── Tampilkan Riwayat Chat ────────────────────────────────────────────────────
for msg in st.session_state.messages:
    # Membedakan avatar user dan bot
    avatar_icon = "👤" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar_icon):
        st.markdown(msg["content"])

# ── Input Chat ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ketik pesan di sini (contoh: 'Apa yang harus dilakukan saat gempa?')..."):
    # Tampilkan input user
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Proses dan tampilkan respon bot
    response = st.session_state.engine.get_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(response)