import streamlit as st
import time
import random
from google import genai
from google.genai import types

st.set_page_config(page_title="AI Mecha Movie Studio", page_icon="🤖", layout="wide")
st.title("🤖 AI MECHA MOVIE STUDIO")
st.caption("AI Story Generator • Live-action mecha • Target 30 menit")
st.info("Aplikasi menulis skenario dan prompt produksi. Belum merender video MP4.")

with st.sidebar:
    st.header("Pengaturan film")
    film_title = st.text_input("Judul film", "Kebangkitan Titan Baja")
    pilot = st.text_input("Nama pilot", "Arka")
    robot = st.text_input("Nama robot utama", "TITAN-01")
    enemy = st.text_input("Nama musuh", "Legiun Obsidian")
    setting = st.text_input("Latar", "Bumi, tahun 2198")
    tone = st.selectbox("Nuansa", ["Epik dan heroik", "Gelap dan serius", "Petualangan dan emosional"])
    language = st.selectbox("Bahasa naskah", ["Indonesia", "Inggris"])
    scene_count = st.slider("Jumlah adegan", 10, 30, 30)
    api_key = st.text_input("Gemini API key", type="password",
        help="Jangan masukkan API Key ke GitHub atau bagikan.")
    create = st.button("✨ TULIS SKENARIO DENGAN AI", type="primary", use_container_width=True)

premise = st.text_area(
    "Premis / ide tambahan",
    "Seorang pilot muda menemukan robot tempur raksasa orisinal untuk melindungi kota-kota Bumi dari armada mecha misterius.",
    height=110
)

def build_prompt():
    return f"""
Tulis naskah film fiksi ilmiah live-action yang sepenuhnya orisinal dengan target total 30 menit.
Judul: {film_title}
Bahasa: {language}
Pilot: {pilot}
Robot utama: {robot}
Musuh: {enemy}
Latar: {setting}
Nuansa: {tone}
Premis: {premise}
Jumlah adegan: tepat {scene_count}.
Bagikan durasi adegan agar total tepat 30 menit.
Buat desain robot, nama, dunia, lambang, dan karakter orisinal, tidak meniru waralaba yang sudah ada.
Alur wajib memiliki pembukaan, pemicu konflik, eskalasi, titik balik, klimaks, resolusi, dan hook penutup.
Jaga konsistensi rupa/warna robot, karakter, kerusakan, lokasi, waktu, dan tujuan tokoh.
Untuk setiap adegan tulis:
ADEGAN [nomor] — [judul]
DURASI:
TUJUAN DRAMATIS:
AKSI VISUAL:
DIALOG NATURAL:
ARAHAN KAMERA:
PROMPT VIDEO (bahasa Inggris):
Prompt video harus menyebut live-action photorealistic, robot berskala meyakinkan,
material logam realistis, gerakan berbobot, fisika masuk akal, pencahayaan sinematik,
desain konsisten, tanpa subtitle, logo, atau watermark.
Jangan mengklaim video sudah dirender. Keluarkan hanya naskah terstruktur.
"""

def generate_with_retry(client, prompt, status):
    # Maksimal 3 percobaan; jeda bertambah jika server sementara sibuk.
    for attempt in range(1, 4):
        try:
            status.update(label=f"Menghubungi Gemini (percobaan {attempt}/3)...")
            return client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.8,
                    max_output_tokens=16000
                )
            )
        except Exception as exc:
            err = str(exc)
            is_503 = "503" in err or "UNAVAILABLE" in err or "ServiceUnavailable" in type(exc).__name__
            if is_503 and attempt < 3:
                delay = (2 ** (attempt - 1) * 8) + random.uniform(0, 3)
                status.update(label=f"Server Gemini sedang sibuk. Mencoba lagi dalam {int(delay)} detik...")
                time.sleep(delay)
                continue
            raise

if create:
    if not api_key.strip():
        st.error("API Key masih kosong. Buat kunci di Google AI Studio lalu tempel di sidebar.")
    elif not premise.strip():
        st.error("Premis cerita masih kosong.")
    else:
        try:
            client = genai.Client(api_key=api_key.strip())
            with st.status("Menyiapkan permintaan ke Gemini...", expanded=True) as status:
                response = generate_with_retry(client, build_prompt(), status)
                screenplay = (response.text or "").strip()
                if not screenplay:
                    raise RuntimeError("Gemini mengembalikan jawaban kosong. Coba lagi dengan jumlah adegan lebih sedikit.")
                st.session_state["screenplay"] = screenplay
                st.session_state["project_title"] = film_title
                status.update(label="Skenario berhasil dibuat!", state="complete", expanded=False)
        except Exception as exc:
            err = str(exc)
            st.error("Generator belum berhasil.")
            if "503" in err or "UNAVAILABLE" in err:
                st.warning("Server Gemini masih sibuk setelah 3 percobaan. Tunggu beberapa menit, lalu tekan tombol generator lagi.")
            elif "429" in err or "RESOURCE_EXHAUSTED" in err or "quota" in err.lower():
                st.warning("Kuota atau batas permintaan Gemini tercapai. Periksa halaman penggunaan dan batas kuota Google AI Studio.")
            elif "API_KEY_INVALID" in err or "API key not valid" in err or "401" in err:
                st.warning("API Key tidak valid. Periksa kembali kunci dari Google AI Studio.")
            elif "403" in err or "PERMISSION_DENIED" in err:
                st.warning("Akses ditolak. Periksa project dan izin Gemini API.")
            elif "404" in err or "NOT_FOUND" in err:
                st.warning("Model tidak ditemukan atau tidak tersedia untuk project ini.")
            else:
                st.warning("Periksa koneksi internet, API Key, dan status layanan Gemini.")
            with st.expander("Detail teknis error"):
                st.code(err[:1800])

if "screenplay" in st.session_state:
    st.success(f"Skenario tersedia: {st.session_state['project_title']}")
    st.text_area("Naskah film", st.session_state["screenplay"], height=650)
    st.download_button(
        "⬇️ Unduh naskah (.txt)",
        st.session_state["screenplay"],
        file_name="naskah_film_mecha.txt",
        mime="text/plain"
    )
else:
    st.subheader("Mulai menulis film")
    st.write("Isi pengaturan di sidebar, masukkan API Key, tulis premis, lalu tekan tombol generator.")
    st.link_button("Buat Gemini API key di Google AI Studio", "https://aistudio.google.com/app/apikey")

st.divider()
st.warning("Versi ini membuat naskah dan prompt, bukan video MP4. API Key jangan dibagikan atau disimpan di repository.")
st.caption("AI Mecha Movie Studio — versi dengan percobaan ulang otomatis untuk error sementara.")
