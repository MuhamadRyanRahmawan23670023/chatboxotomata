import re

# ── STATES UMUM ──────────────────────────────────────────────────────────────
STATE_GREET         = "GREET"
STATE_DARURAT       = "DARURAT"
STATE_EVAKUASI      = "EVAKUASI"
STATE_PERTOLONGAN   = "PERTOLONGAN_PERTAMA"
STATE_TAS_SIAGA     = "TAS_SIAGA"
STATE_LOGISTIK      = "LOGISTIK"
STATE_PSIKOSOSIAL   = "PSIKOSOSIAL"
STATE_INFO_CUACA    = "INFO_CUACA"
STATE_RELAWAN       = "RELAWAN"
STATE_FAREWELL      = "FAREWELL"
STATE_UNKNOWN       = "UNKNOWN"

# ── STATES BENCANA (INFO, PENANGANAN, PASCA) ─────────────────────────────────
STATE_GEMPA_INFO       = "GEMPA_INFO"
STATE_GEMPA_PENANGANAN = "GEMPA_PENANGANAN"
STATE_GEMPA_PASCA      = "GEMPA_PASCA"

STATE_BANJIR_INFO       = "BANJIR_INFO"
STATE_BANJIR_PENANGANAN = "BANJIR_PENANGANAN"
STATE_BANJIR_PASCA      = "BANJIR_PASCA"

STATE_TSUNAMI_INFO       = "TSUNAMI_INFO"
STATE_TSUNAMI_PENANGANAN = "TSUNAMI_PENANGANAN"
STATE_TSUNAMI_PASCA      = "TSUNAMI_PASCA"

STATE_KEBAKARAN_INFO       = "KEBAKARAN_INFO"
STATE_KEBAKARAN_PENANGANAN = "KEBAKARAN_PENANGANAN"
STATE_KEBAKARAN_PASCA      = "KEBAKARAN_PASCA"

STATE_GUNUNG_INFO       = "GUNUNG_INFO"
STATE_GUNUNG_PENANGANAN = "GUNUNG_PENANGANAN"
STATE_GUNUNG_PASCA      = "GUNUNG_PASCA"

# ── POLA REGEX ───────────────────────────────────────────────────────────────
# Urutan sangat penting! Mesin membaca dari atas ke bawah.
PATTERNS = [
    (STATE_GREET,         r"\b(halo|hai|hi|hello|selamat|mulai|start|menu)\b"),
    (STATE_DARURAT,       r"\b(darurat|sos|tolong|bahaya|bantuan darurat|emergency|terjebak)\b"),
    
    # --- GEMPA BUMI ---
    # 1. Pasca (setelah kejadian) dicek paling pertama
    (STATE_GEMPA_PASCA,      r"(?=.*\bgempa\b)(?=.*\b(pasca|setelah|usai|berakhir|pemulihan)\b)"),
    # 2. Info dasar (kata "apa" diganti "apa itu" atau "arti" agar tidak bentrok)
    (STATE_GEMPA_INFO,       r"(?=.*\bgempa\b)(?=.*\b(info|apa itu|pengertian|jelaskan|penyebab|tentang|arti)\b)"),
    # 3. Penanganan spesifik (saat kejadian)
    (STATE_GEMPA_PENANGANAN, r"(?=.*\bgempa\b)(?=.*\b(saat|ketika|penanganan|cara|lakukan|mengatasi|hadapi)\b)"),
    # 4. Fallback (jika user hanya mengetik kata "gempa" saja)
    (STATE_GEMPA_PENANGANAN, r"\b(gempa|earthquake|guncangan|lindu)\b"), 
    
    # --- BANJIR ---
    (STATE_BANJIR_PASCA,      r"(?=.*\bbanjir\b)(?=.*\b(pasca|setelah|usai|berakhir|pemulihan)\b)"),
    (STATE_BANJIR_INFO,       r"(?=.*\bbanjir\b)(?=.*\b(info|apa itu|pengertian|jelaskan|penyebab|tentang|arti)\b)"),
    (STATE_BANJIR_PENANGANAN, r"(?=.*\bbanjir\b)(?=.*\b(saat|ketika|penanganan|cara|lakukan|mengatasi|hadapi)\b)"),
    (STATE_BANJIR_PENANGANAN, r"\b(banjir|bandang|genangan|luapan)\b"), 

    # --- TSUNAMI ---
    (STATE_TSUNAMI_PASCA,      r"(?=.*\btsunami\b)(?=.*\b(pasca|setelah|usai|berakhir|pemulihan)\b)"),
    (STATE_TSUNAMI_INFO,       r"(?=.*\btsunami\b)(?=.*\b(info|apa itu|pengertian|jelaskan|penyebab|tentang|arti)\b)"),
    (STATE_TSUNAMI_PENANGANAN, r"(?=.*\btsunami\b)(?=.*\b(saat|ketika|penanganan|cara|lakukan|mengatasi|hadapi)\b)"),
    (STATE_TSUNAMI_PENANGANAN, r"\b(tsunami|gelombang besar|ombak raksasa)\b"), 

    # --- KEBAKARAN ---
    (STATE_KEBAKARAN_PASCA,      r"(?=.*\b(kebakaran|api)\b)(?=.*\b(pasca|setelah|usai|berakhir|pemulihan)\b)"),
    (STATE_KEBAKARAN_INFO,       r"(?=.*\b(kebakaran|api)\b)(?=.*\b(info|apa itu|pengertian|jelaskan|penyebab|tentang|arti)\b)"),
    (STATE_KEBAKARAN_PENANGANAN, r"(?=.*\b(kebakaran|api)\b)(?=.*\b(saat|ketika|penanganan|cara|lakukan|mengatasi|hadapi)\b)"),
    (STATE_KEBAKARAN_PENANGANAN, r"\b(kebakaran|api|terbakar|asap tebal|damkar)\b"), 

    # --- GUNUNG API ---
    (STATE_GUNUNG_PASCA,      r"(?=.*\b(gunung|erupsi|letusan)\b)(?=.*\b(pasca|setelah|usai|berakhir|pemulihan)\b)"),
    (STATE_GUNUNG_INFO,       r"(?=.*\b(gunung|erupsi|letusan)\b)(?=.*\b(info|apa itu|pengertian|jelaskan|penyebab|tentang|arti)\b)"),
    (STATE_GUNUNG_PENANGANAN, r"(?=.*\b(gunung|erupsi|letusan)\b)(?=.*\b(saat|ketika|penanganan|cara|lakukan|mengatasi|hadapi)\b)"),
    (STATE_GUNUNG_PENANGANAN, r"\b(gunung|erupsi|lava|abu vulkanik|letusan)\b"), 

    # --- MENU LAINNYA ---
    (STATE_EVAKUASI,      r"\b(evakuasi|mengungsi|jalur|titik kumpul|shelter|pengungsian|posko)\b"),
    (STATE_PERTOLONGAN,   r"\b(pertolongan|p3k|luka|pingsan|patah tulang|pendarahan|medis)\b"),
    (STATE_TAS_SIAGA,     r"\b(tas siaga|tsb|tas darurat|perlengkapan|persiapan|checklist)\b"),
    (STATE_LOGISTIK,      r"\b(logistik|makanan|air bersih|obat|tenda|distribusi|bantuan logistik)\b"),
    (STATE_PSIKOSOSIAL,   r"\b(trauma|stress|psikologi|mental|ketakutan|panik|psikososial)\b"),
    (STATE_INFO_CUACA,    r"\b(cuaca|bmkg|status|peringatan dini|prakiraan|iklim|hujan)\b"),
    (STATE_RELAWAN,       r"\b(relawan|donasi|volunteer|sukarelawan|membantu|sumbang)\b"),
    (STATE_FAREWELL,      r"\b(bye|dadah|keluar|selesai|terima kasih|makasih|sampai jumpa)\b"),
]

def detect_intent(text: str) -> str:
    text = text.lower()
    for state, pattern in PATTERNS:
        if re.search(pattern, text):
            return state
    return STATE_UNKNOWN

class FSM:
    def __init__(self):
        self.state = STATE_GREET
        self.prev_state = None

    def transition(self, user_input: str) -> str:
        self.prev_state = self.state
        self.state = detect_intent(user_input)
        return self.state