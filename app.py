import streamlit as st
import json
from datetime import datetime
from google import genai

st.set_page_config(page_title="AI Mecha Movie Studio", page_icon="🤖", layout="wide")
st.title("🤖 AI MECHA MOVIE STUDIO")
st.caption("AI Story Generator • Live-action mecha • Target 30 menit")

st.info(
    "Versi ini memakai Gemini untuk menulis skenario yang benar-benar baru. "
    "Generator menghasilkan naskah dan prompt produksi, bukan file video MP4."
)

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
    model = st.selectbox("Model Gemini", ["gemini-3.8-flash", "gemini-3.5-flash"])
    api_key = st.text_input("Gemini API key", type="password",
                            help="Kunci hanya digunakan saat permintaan berlangsung. Jangan masukkan ke GitHub.")
    create = st.button("✨ TULIS SKENARIO DENGAN AI", type="primary", use_container_width=True)

premise = st.text_area(
    "Premis / ide tambahan",
    "Seorang pilot muda menemukan robot tempur purba untuk melindungi kota-kota Bumi dari armada mecha misterius.",
    height=110
)

def build_prompt():
    return f"""
Anda adalah penulis skenario dan showrunner film fiksi ilmiah live-action.
Tulis naskah film orisinal dengan target durasi total 30 menit.
Judul: {film_title}
Bahasa: {language}
Pilot: {pilot}
Robot utama: {robot}
Musuh: {enemy}
Latar: {setting}
Nuansa: {tone}
Premis: {premise}
Jumlah adegan: tepat {scene_count}.

Bagi durasi seluruh adegan agar jumlahnya tepat 30 menit. Jangan menganggap setiap adegan satu menit bila jumlah adegan bukan 30.
Gunakan dunia, nama, lambang, dan desain mecha orisinal; jangan menyalin karakter atau desain waralaba yang sudah ada.

Alur harus punya pembukaan, pemicu konflik, eskalasi, titik balik, klimaks, resolusi, dan hook penutup.
Jaga kontinuitas nama tokoh, rupa dan warna robot, kerusakan, lokasi, waktu, dan tujuan karakter.

Untuk SETIAP adegan tulis:
ADEGAN [nomor] — [judul]
Durasi:
Tujuan dramatis:
Aksi visual rinci:
Dialog natural (beberapa baris bila ada tokoh):
Arahan kamera:
PROMPT VIDEO (bahasa Inggris, siap ditempel ke generator video):

Prompt video harus menyebut live-action photorealistic, skala robot meyakinkan, material logam realistis, gerakan berbobot dan fisika masuk akal, pencahayaan sinematik, kontinuitas desain robot dan karakter, serta tanpa subtitle, logo, atau watermark.
Setiap adegan harus mengubah situasi atau karakter; hindari pengulangan.
Jangan menyatakan video sudah dirender. Keluarkan hanya paket naskah terstruktur.
"""

if create:
    if not api_key.strip():
        st.error("Masukkan Gemini API key. Buat kunci melalui Google AI Studio.")
    else:
        try:
            with st.spinner("Gemini sedang menulis skenario. Tunggu beberapa saat..."):
                client = genai.Client(api_key=api_key.strip())
                response = client.interactions.create(
                    model=model,
                    input=build_prompt(),
                    store=False
                )
                screenplay = response.output_text
                if not screenplay:
                    raise ValueError("AI tidak mengembalikan teks. Coba lagi.")
                st.session_state["screenplay"] = screenplay
                st.session_state["project_title"] = film_title
                st.session_state["model_used"] = model
        except Exception as exc:
            st.error(f"Permintaan AI gagal: {exc}")
            st.caption("Periksa API key, nama model, koneksi, dan kuota akun Google AI Studio.")

if "screenplay" in st.session_state:
    st.success(f"Skenario berhasil dibuat: {st.session_state['project_title']}")
    st.caption(f"Model: {st.session_state['model_used']}")
    st.text_area("Naskah film", st.session_state["screenplay"], height=650)
    st.download_button(
        "⬇️ Unduh naskah (.txt)",
        st.session_state["screenplay"],
        file_name="naskah_film_mecha.txt",
        mime="text/plain"
    )
else:
    st.subheader("Mulai menulis film")
    st.write("Isi premis dan pengaturan di atas, masukkan API key, lalu tekan tombol generator.")
    st.link_button("Buat Gemini API key di Google AI Studio", "https://aistudio.google.com/app/apikey")

st.divider()
st.warning(
    "Pembuatan naskah AI memerlukan API key dan tunduk pada kuota serta ketentuan layanan Google. "
    "Aplikasi ini belum membuat gambar, suara, atau video MP4."
)
st.caption("AI Mecha Movie Studio — prototipe penulisan skenario.")
