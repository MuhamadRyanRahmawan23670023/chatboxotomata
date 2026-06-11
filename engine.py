import random
from FSM import *

RESPONSES = {
    STATE_GREET: [
        "Halo! Saya **SiagaBot** 🤝\nSiap membantu Anda dalam situasi krisis dan bencana alam.\n\n"
        "Anda bisa mengetik topik secara spesifik, contoh:\n"
        "- *'Apa itu gempa?'* (Untuk informasi)\n"
        "- *'Cara penanganan banjir'* (Untuk panduan saat kejadian)\n"
        "- *'Apa yang dilakukan setelah tsunami?'* (Untuk pasca bencana)\n\n"
        "Atau pilih menu yang tersedia di layar utama."
    ],
    STATE_DARURAT: [
        "🚨 **MODE DARURAT — TETAP TENANG**\n\n"
        "**Hubungi segera:**\n"
        "- 🔴 SAR/Basarnas: **115**\n"
        "- 🔴 Ambulans: **118** atau **119**\n"
        "- 🔴 Pemadam Kebakaran: **113**\n"
        "- 🔴 BNPB: **117**\n"
        "- 🔴 Polisi: **110**\n\n"
        "**📍 Bagikan lokasi Anda:** Buka Google Maps → tekan lama pada titik lokasi → salin koordinat → kirim ke petugas/keluarga."
    ],

    # ==========================================
    # GEMPA BUMI
    # ==========================================
    STATE_GEMPA_INFO: [
        "ℹ️ **INFORMASI BENCANA: GEMPA BUMI**\n\n"
        "**Apa itu Gempa Bumi?**\n"
        "Gempa bumi adalah getaran atau guncangan yang terjadi di permukaan bumi akibat pelepasan energi dari dalam secara tiba-tiba yang menciptakan gelombang seismik.\n\n"
        "**Penyebab Umum:**\n"
        "1. Pergeseran lempeng tektonik (Gempa Tektonik).\n"
        "2. Aktivitas gunung api (Gempa Vulkanik).\n\n"
        "💡 *Tips: Indonesia berada di Cincin Api Pasifik (Ring of Fire), membuat wilayah kita sangat rawan gempa.*"
    ],
    STATE_GEMPA_PENANGANAN: [
        "🌍 **SAAT TERJADI GEMPA — PENANGANAN DARURAT:**\n\n"
        "**Jika di dalam ruangan:**\n"
        "1. **Drop, Cover, Hold On:** Merunduk, berlindung di bawah meja kokoh, dan berpegangan erat.\n"
        "2. Lindungi kepala dan leher dengan tangan atau bantal.\n"
        "3. Jangan gunakan lift. Jauhi kaca, jendela, dan lemari yang bisa rubuh.\n\n"
        "**Jika di luar ruangan:**\n"
        "Jauhi gedung, tiang listrik, pohon, dan papan reklame. Cari tanah lapang.\n\n"
        "**Jika di kendaraan:**\n"
        "Berhenti perlahan di tempat aman, tetap di dalam mobil, hindari berhenti di bawah jembatan/pohon."
    ],
    STATE_GEMPA_PASCA: [
        "🏗️ **SETELAH GEMPA BUMI — TINDAKAN PASCA BENCANA:**\n\n"
        "1. **Segera keluar dari gedung** menggunakan tangga darurat setelah guncangan berhenti.\n"
        "2. **Waspada gempa susulan** (aftershock) yang bisa meruntuhkan bangunan yang sudah retak.\n"
        "3. **Periksa luka** diri sendiri dan orang di sekitar, berikan P3K jika bisa.\n"
        "4. **Jangan nyalakan api/saklar listrik** jika mencium bau gas bocor.\n"
        "5. Jika berada di daerah pesisir pantai dan guncangan terasa kuat, segera evakuasi ke dataran tinggi untuk **mencegah risiko Tsunami**."
    ],

    # ==========================================
    # BANJIR
    # ==========================================
    STATE_BANJIR_INFO: [
        "ℹ️ **INFORMASI BENCANA: BANJIR**\n\n"
        "**Apa itu Banjir?**\n"
        "Banjir adalah peristiwa saat air menggenangi daratan yang biasanya kering. \n\n"
        "**Jenis Banjir:**\n"
        "- **Banjir Genangan:** Terjadi perlahan karena curah hujan tinggi dan drainase buruk.\n"
        "- **Banjir Bandang:** Datang sangat tiba-tiba dengan arus deras, membawa lumpur dan material, biasanya di daerah pegunungan.\n"
        "- **Banjir Rob:** Naiknya air laut ke daratan pesisir."
    ],
    STATE_BANJIR_PENANGANAN: [
        "🌊 **SAAT TERJADI BANJIR — PENANGANAN DARURAT:**\n\n"
        "1. **Naik ke tempat tinggi:** Pindah ke lantai 2 atau area yang lebih tinggi.\n"
        "2. **Matikan listrik:** Cabut semua alat elektronik dan matikan aliran listrik dari panel utama (MCB).\n"
        "3. **Amankan dokumen:** Masukkan dokumen penting ke dalam plastik kedap air.\n"
        "4. **Jangan berjalan/berkendara di arus air:** Air setinggi lutut dengan arus deras bisa menyeret manusia. Hindari genangan karena berpotensi ada lubang atau tersetrum."
    ],
    STATE_BANJIR_PASCA: [
        "🏗️ **SETELAH BANJIR — TINDAKAN PASCA BENCANA:**\n\n"
        "1. **Jangan langsung menyalakan listrik:** Pastikan instalasi listrik sudah kering total dan diperiksa oleh ahlinya.\n"
        "2. **Bersihkan rumah:** Gunakan desinfektan untuk membersihkan lumpur karena membawa bakteri penyakit (seperti Leptospirosis dari kencing tikus).\n"
        "3. **Periksa makanan/minuman:** Buang makanan yang sudah terkontaminasi air banjir.\n"
        "4. Waspada terhadap binatang berbisa (ular, lipan) yang mungkin masuk ke rumah untuk mencari tempat kering."
    ],

    # ==========================================
    # TSUNAMI
    # ==========================================
    STATE_TSUNAMI_INFO: [
        "ℹ️ **INFORMASI BENCANA: TSUNAMI**\n\n"
        "**Apa itu Tsunami?**\n"
        "Rangkaian gelombang laut besar yang dipicu oleh gempa bumi di dasar laut, letusan gunung api bawah laut, atau longsor bawah laut.\n\n"
        "**Tanda-tanda Alam (Rumus 20-20-20):**\n"
        "Jika terjadi gempa selama **20 detik**, Anda punya waktu **20 menit** untuk lari ke ketinggian minimal **20 meter**.\n"
        "- Air laut tiba-tiba surut drastis.\n"
        "- Terdengar suara gemuruh keras dari arah laut seperti suara pesawat jet."
    ],
    STATE_TSUNAMI_PENANGANAN: [
        "🌊 **⚠️ SAAT TSUNAMI — PENANGANAN DARURAT:**\n\n"
        "1. **LARI KE DATARAN TINGGI SEKARANG:** Jangan tunggu peringatan sirine jika Anda merasakan gempa kuat di pinggir pantai.\n"
        "2. **Tinggalkan kendaraan:** Kendaraan akan terjebak macet. Berlarilah menjauhi pantai menuju bukit atau gedung beton yang sangat tinggi & kokoh.\n"
        "3. **Jangan dekati pantai** untuk melihat air surut atau ikan yang terdampar. Itu adalah jebakan sebelum gelombang mematikan datang."
    ],
    STATE_TSUNAMI_PASCA: [
        "🏗️ **SETELAH TSUNAMI — TINDAKAN PASCA BENCANA:**\n\n"
        "1. **Tetap di tempat aman:** Gelombang tsunami datang berulang kali. Gelombang pertama biasanya bukan yang paling besar. Jangan turun sebelum ada arahan resmi dari BMKG/Pemerintah.\n"
        "2. Jauhi area genangan karena kemungkinan terkontaminasi zat berbahaya atau ada aliran listrik.\n"
        "3. Jauhi reruntuhan bangunan, jembatan, dan jalan yang rusak parah."
    ],

    # ==========================================
    # KEBAKARAN
    # ==========================================
    STATE_KEBAKARAN_INFO: [
        "ℹ️ **INFORMASI BENCANA: KEBAKARAN**\n\n"
        "**Penyebab Umum:**\n"
        "Korsleting listrik, kebocoran gas LPG, puntung rokok yang tidak dimatikan, atau pembakaran sampah yang merambat.\n\n"
        "**Segitiga Api:**\n"
        "Api terbentuk karena bertemunya 3 unsur: Panas, Oksigen, dan Bahan Bakar. Untuk memadamkan api, kita harus memutus salah satu dari 3 unsur ini (misalnya menutup api dengan karung goni basah memutus oksigen)."
    ],
    STATE_KEBAKARAN_PENANGANAN: [
        "🔥 **SAAT KEBAKARAN — PENANGANAN DARURAT:**\n\n"
        "1. **Jangan panik & teriak:** Teriak 'Kebakaran!' untuk memperingatkan orang lain.\n"
        "2. **Evakuasi merangkak:** Asap beracun bergerak ke atas. Merangkaklah di lantai dan tutup hidung/mulut dengan kain basah.\n"
        "3. **Jangan gunakan lift:** Gunakan tangga darurat.\n"
        "4. Cek pintu sebelum dibuka; jika daun pintu atau gagang terasa panas, JANGAN DIBUKA, cari jalan lain.\n"
        "5. Hubungi Pemadam: **113**."
    ],
    STATE_KEBAKARAN_PASCA: [
        "🏗️ **SETELAH KEBAKARAN — TINDAKAN PASCA BENCANA:**\n\n"
        "1. **Jangan masuk ke bangunan** yang terbakar sebelum pihak berwenang menyatakan struktur bangunan aman dan titik api benar-benar padam.\n"
        "2. Hubungi pihak asuransi (jika ada) dan dokumentasikan kerusakan dari luar gedung.\n"
        "3. Jika pakaian Anda sempat terbakar, dinginkan luka bakar hanya dengan air mengalir selama 15-20 menit, JANGAN oleskan pasta gigi atau kecap."
    ],

    # ==========================================
    # GUNUNG API / ERUPSI
    # ==========================================
    STATE_GUNUNG_INFO: [
        "ℹ️ **INFORMASI BENCANA: ERUPSI GUNUNG API**\n\n"
        "**Level Status Gunung Api (di Indonesia):**\n"
        "- **Level 1 (Normal):** Tidak ada aktivitas magma mencolok.\n"
        "- **Level 2 (Waspada):** Ada peningkatan aktivitas seismik.\n"
        "- **Level 3 (Siaga):** Menuju letusan utama, radius berbahaya dikosongkan.\n"
        "- **Level 4 (Awas):** Letusan sedang/segera terjadi, **evakuasi total**.\n\n"
        "**Bahaya Utama:**\n"
        "Awan panas (wedhus gembel), abu vulkanik, lontaran batu, dan gas beracun."
    ],
    STATE_GUNUNG_PENANGANAN: [
        "🌋 **SAAT ERUPSI — PENANGANAN DARURAT:**\n\n"
        "1. **Segera Evakuasi:** Jika Anda berada di radius bahaya, segera pergi ke titik kumpul yang ditetapkan pemerintah.\n"
        "2. **Gunakan Masker (N95) & Kacamata:** Lindungi pernapasan dan mata dari abu vulkanik tajam (jangan pakai lensa kontak).\n"
        "3. Tutup rapat jendela dan pintu rumah jika berada di luar radius merah namun terdampak hujan abu.\n"
        "4. Lindungi sumber air bersih dan makanan agar tidak terkontaminasi abu."
    ],
    STATE_GUNUNG_PASCA: [
        "🏗️ **SETELAH ERUPSI — TINDAKAN PASCA BENCANA:**\n\n"
        "1. **Bersihkan atap rumah:** Jika abu menumpuk di atap, segera bersihkan. Abu vulkanik sangat berat dan bisa membuat atap ambruk, terutama jika basah terkena hujan.\n"
        "2. **Waspada Lahar Dingin:** Jika turun hujan lebat setelah erupsi, waspadai aliran lahar dingin di sungai-sungai yang berhulu di gunung tersebut.\n"
        "3. Tetap pantau informasi dari pos pengamatan atau situs **vsi.esdm.go.id** (PVMBG)."
    ],

    # ==========================================
    # MENU UMUM LAINNYA
    # ==========================================
    STATE_EVAKUASI: [
        "🚶 **PROSEDUR EVAKUASI:**\n\n"
        "- Ikuti rambu evakuasi (tanda panah hijau).\n"
        "- Bantu lansia, ibu hamil, anak-anak, & penyandang disabilitas.\n"
        "- Bawa Tas Siaga Bencana.\n"
        "- Menuju titik kumpul terbuka dan tunggu instruksi BPBD."
    ],
    STATE_PERTOLONGAN: [
        "🩹 **PERTOLONGAN PERTAMA DARURAT (P3K):**\n\n"
        "**Pendarahan:** Tekan luka kuat-kuat dengan kain bersih/kasa tebal.\n"
        "**Patah Tulang:** Imobilisasi (jangan gerakkan) menggunakan kayu/kardus kaku sebagai bidai.\n"
        "**Luka Bakar:** Siram dengan air biasa yang mengalir selama 15-20 menit. JANGAN pakai pasta gigi atau es batu.\n"
        "📞 Butuh Medis? Hubungi **119**."
    ],
    STATE_TAS_SIAGA: [
        "🎒 **CHECKLIST TAS SIAGA BENCANA (TSB):**\n\n"
        "☐ Air minum & Makanan tahan lama (biskuit, kurma) untuk 3 hari.\n"
        "☐ Kotak P3K & obat-obatan pribadi.\n"
        "☐ Senter, peluit, dan baterai cadangan.\n"
        "☐ Dokumen penting (KTP, KK, Ijazah) di dalam plastik kedap air.\n"
        "☐ Uang tunai secukupnya.\n"
        "☐ Pakaian ganti & perlengkapan kebersihan diri."
    ],
    STATE_LOGISTIK: [
        "📦 **BANTUAN & LOGISTIK:**\n\n"
        "Jika Anda di posko pengungsian, koordinasikan pembagian makanan dengan petugas BPBD. Prioritaskan:\n"
        "1. Bayi & Balita (susu, MPASI)\n"
        "2. Lansia & Orang sakit\n"
        "3. Ibu Hamil/Menyusui\n\n"
        "Pusat info distribusi: **bnpb.go.id**"
    ],
    STATE_PSIKOSOSIAL: [
        "🧠 **DUKUNGAN PSIKOSOSIAL (TRAUMA):**\n\n"
        "Merasa takut, cemas, atau sulit tidur setelah bencana adalah hal yang sangat wajar. \n"
        "- Jangan pendam sendiri, berceritalah dengan keluarga/teman.\n"
        "- Lakukan rutinitas kecil secara bertahap.\n"
        "- Jika trauma berlanjut mengganggu aktivitas harian, hubungi layanan konseling jiwa: **119 ekstensi 8**."
    ],
    STATE_INFO_CUACA: [
        "☀️ **INFO CUACA & STATUS RESMI:**\n\n"
        "Pastikan Anda mendapat informasi HANYA dari sumber resmi untuk mencegah Hoax:\n"
        "- Cuaca & Gempa: **bmkg.go.id**\n"
        "- Status Gunung Api: **vsi.esdm.go.id**\n"
        "- Informasi Penanganan: **bnpb.go.id**"
    ],
    STATE_RELAWAN: [
        "🤝 **RELAWAN & DONASI:**\n\n"
        "- **BNPB:** bnpb.go.id/relawan\n"
        "- **PMI:** pmi.or.id/donasi\n"
        "Sangat disarankan menyalurkan bantuan melalui lembaga resmi yang terverifikasi agar penyebaran logistik merata."
    ],
    STATE_FAREWELL: [
        "Sama-sama! Terima kasih telah menggunakan **SiagaBot**. Tetap waspada, siapkan Tas Siaga Anda, dan jaga keselamatan diri dan keluarga! 🙏"
    ],
    STATE_UNKNOWN: [
        "Maaf, saya belum memahami kalimat tersebut. 🤔\n\n"
        "Anda bisa mengetik spesifik seperti:\n"
        "- *'Info Gempa'* atau *'Saat Gempa'*\n"
        "- *'Apa itu Tsunami'* atau *'Setelah Tsunami'*\n"
        "- *'Cara mengatasi kebakaran'*\n"
        "Atau ketik **'Menu'** untuk kembali ke awal."
    ],
}

class ChatEngine:
    def __init__(self):
        self.fsm = FSM()

    def get_response(self, user_input: str) -> str:
        state = self.fsm.transition(user_input)
        return random.choice(RESPONSES[state])

    def reset(self):
        self.fsm = FSM()