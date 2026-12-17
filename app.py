import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="AI Mecha Movie Studio", page_icon="🤖", layout="wide")
st.title("🤖 AI MECHA MOVIE STUDIO")
st.caption("AI Story Generator • Live-action mecha • Target 30 menit")
st.info("Generator ini menulis naskah dan prompt produksi dengan Gemini. Belum merender video MP4.")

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
    api_key = st.text_input("Gemini API key", type="password", help="Jangan masukkan ke GitHub atau bagikan.")
    create = st.button("✨ TULIS SKENARIO DENGAN AI", type="primary", use_container_width=True)

premise = st.text_area("Premis / ide tambahan",
    "Seorang pilot muda menemukan robot tempur purba untuk melindungi kota-kota Bumi dari armada mecha misterius.",
    height=110)

def build_prompt():
    return f"""
Tulis naskah film fiksi ilmiah live-action ORISINAL dengan target total 30 menit.
Judul: {film_title}; Bahasa: {language}; Pilot: {pilot}; Robot: {robot};
Musuh: {enemy}; Latar: {setting}; Nuansa: {tone}; Premis: {premise}.
Buat tepat {scene_count} adegan dan bagikan durasi agar total 30 menit.
Gunakan desain robot dan dunia orisinal, jangan meniru waralaba yang sudah ada.
Pastikan alur memiliki pembukaan, konflik, eskalasi, titik balik, klimaks, resolusi dan hook.
Jaga konsistensi rupa/warna robot, tokoh, kerusakan, lokasi dan waktu.
Untuk setiap adegan tulis nomor/judul, durasi, tujuan dramatis, aksi visual rinci,
dialog natural, arahan kamera, serta PROMPT VIDEO berbahasa Inggris.
Prompt video wajib menyebut live-action photorealistic, skala robot meyakinkan,
material logam realistis, gerakan berbobot, fisika masuk akal, pencahayaan sinematik,
desain konsisten, tanpa subtitle, logo, atau watermark.
Setiap adegan harus memajukan cerita. Keluarkan hanya naskah terstruktur.
Jangan mengklaim video sudah dirender.
"""

if create:
    if not api_key.strip():
        st.error("API Key masih kosong. Buat kunci di Google AI Studio lalu tempel di sidebar.")
    elif not premise.strip():
        st.error("Premis cerita masih kosong.")
    else:
        try:
            with st.spinner("Gemini sedang menulis skenario..."):
                client = genai.Client(api_key=api_key.strip())
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=build_prompt(),
                    config=types.GenerateContentConfig(temperature=0.8, max_output_tokens=16000)
                )
                text = (response.text or "").strip()
                if not text:
                    raise RuntimeError("Gemini tidak mengembalikan teks. Coba kurangi jumlah adegan.")
                st.session_state["screenplay"] = text
                st.session_state["project_title"] = film_title
        except Exception as exc:
            err = str(exc)
            st.error("Generator gagal menjalankan permintaan Gemini.")
            if "API_KEY_INVALID" in err or "API key not valid" in err or "401" in err:
                st.warning("API Key tidak valid. Periksa kunci dari Google AI Studio.")
            elif "429" in err or "RESOURCE_EXHAUSTED" in err or "quota" in err.lower():
                st.warning("Kuota/batas permintaan Gemini tercapai. Periksa kuota atau coba lagi nanti.")
            elif "403" in err or "PERMISSION_DENIED" in err:
                st.warning("Akses API ditolak. Periksa project dan status Gemini API.")
            elif "404" in err or "NOT_FOUND" in err:
                st.warning("Model tidak tersedia untuk API Key/project ini.")
            else:
                st.warning("Periksa koneksi, API Key, dan status Gemini.")
            with st.expander("Detail teknis error"):
                st.code(err[:1500])

if "screenplay" in st.session_state:
    st.success(f"Skenario berhasil dibuat: {st.session_state['project_title']}")
    st.text_area("Naskah film", st.session_state["screenplay"], height=650)
    st.download_button("⬇️ Unduh naskah (.txt)", st.session_state["screenplay"],
        file_name="naskah_film_mecha.txt", mime="text/plain")
else:
    st.subheader("Mulai menulis film")
    st.write("Isi pengaturan di sidebar, masukkan API Key, tulis premis, lalu tekan tombol generator.")
    st.link_button("Buat Gemini API key di Google AI Studio", "https://aistudio.google.com/app/apikey")

st.divider()
st.warning("Jaga API Key tetap rahasia. Kuota mengikuti ketentuan Google AI Studio. Versi ini menghasilkan naskah, belum video MP4.")
