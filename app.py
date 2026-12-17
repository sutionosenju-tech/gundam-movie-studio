import streamlit as st
import json
from datetime import datetime

st.set_page_config(page_title="AI Mecha Movie Studio", page_icon="🤖", layout="wide")

st.title("🤖 AI MECHA MOVIE STUDIO")
st.caption("Studio pra-produksi film live-action mecha — versi gratis tanpa API key.")
st.info(
    "Versi awal ini otomatis menyusun konsep, skenario, dialog, dan prompt video. "
    "Aplikasi belum merender video AI menjadi MP4; tahap rendering akan ditambahkan "
    "setelah generator naskah berhasil diuji."
)

with st.sidebar:
    st.header("Pengaturan film")
    film_title = st.text_input("Judul film", "Kebangkitan Titan Baja")
    pilot_name = st.text_input("Nama pilot utama", "Arka")
    robot_name = st.text_input("Nama robot utama", "TITAN-01")
    enemy_name = st.text_input("Nama ancaman / musuh", "Legiun Obsidian")
    setting = st.text_input("Lokasi dunia cerita", "Bumi, tahun 2198")
    tone = st.selectbox("Nuansa cerita", ["Epik dan heroik", "Gelap dan serius", "Petualangan dan emosional"])
    language = st.selectbox("Bahasa dialog", ["Indonesia", "Inggris"])
    scene_count = st.slider("Jumlah adegan", 10, 30, 30)
    generate = st.button("⚡ BUAT FILM OTOMATIS", type="primary", use_container_width=True)

def build_scenes(title, pilot, robot, enemy, setting, tone, count, language):
    beats = [
        ("Dunia di ambang krisis", "Kehidupan manusia berubah ketika ancaman raksasa muncul di cakrawala."),
        ("Tanda bahaya", "Sistem pertahanan mendeteksi energi asing mendekati wilayah penduduk."),
        ("Pilot dipanggil", f"{pilot} menerima panggilan darurat dan mengetahui bahwa {robot} mungkin satu-satunya harapan."),
        ("Rahasia masa lalu", "Sebuah rekaman lama mengungkap alasan proyek robot tempur dirahasiakan."),
        ("Serangan pertama", f"{enemy} melancarkan serangan dan memaksa pasukan bertahan mundur."),
        ("Keputusan sulit", f"{pilot} harus memilih antara menyelamatkan warga atau mengejar sumber serangan."),
        ("Persiapan peluncuran", f"Teknisi menyiapkan {robot} di hanggar bawah tanah yang bergetar."),
        ("Pertempuran pembuka", f"{robot} menghadapi unit pengintai {enemy} di kawasan industri kosong."),
        ("Kemenangan sementara", "Musuh mundur, tetapi sensor menunjukkan bahwa pertempuran tadi hanyalah umpan."),
        ("Kota terancam", "Gelombang serangan baru bergerak menuju pusat kota."),
        ("Evakuasi", "Pilot membantu tim penyelamat membuka jalur evakuasi warga."),
        ("Kerusakan berat", f"{robot} mengalami kerusakan dan kehilangan sebagian daya."),
        ("Konflik batin", f"{pilot} meragukan kemampuannya untuk mengendalikan {robot}."),
        ("Dukungan rekan", "Seorang rekan mengingatkan pilot bahwa keberanian berarti tetap bertindak saat takut."),
        ("Sinyal misterius", "Sinyal dari fasilitas terbengkalai memberi petunjuk kelemahan lawan."),
        ("Misi penyusupan", "Tim kecil bergerak menuju fasilitas itu melewati reruntuhan."),
        ("Penemuan mengejutkan", "Mereka menemukan bahwa ancaman memiliki hubungan dengan eksperimen manusia."),
        ("Pengkhianatan", "Seseorang membocorkan posisi tim kepada pasukan lawan."),
        ("Terjebak", "Pilot dan tim terkepung di dalam fasilitas yang mulai runtuh."),
        ("Pelarian dramatis", f"{pilot} membawa data penting kembali ke hanggar dengan bantuan {robot}."),
        ("Rencana terakhir", "Komandan menyusun strategi untuk menghentikan pusat kendali musuh."),
        ("Peningkatan sistem", f"Teknisi mengaktifkan mode daya darurat pada {robot}, dengan risiko besar."),
        ("Serangan besar", f"{enemy} mengerahkan unit tempur utama ke medan pertempuran."),
        ("Duel penentu", f"{robot} berhadapan langsung dengan komandan lapis baja {enemy}."),
        ("Hampir kalah", "Sistem kendali padam dan pilot kehilangan komunikasi dengan markas."),
        ("Bangkit kembali", f"{pilot} mengandalkan insting dan pesan tim untuk menggerakkan {robot} kembali."),
        ("Serangan balasan", "Pilot menemukan celah pertahanan lawan dan melancarkan manuver berisiko."),
        ("Pusat kendali runtuh", "Sumber serangan berhasil dinonaktifkan, tetapi reaktor mulai tidak stabil."),
        ("Pengorbanan dan penyelamatan", "Tim bekerja sama menyelamatkan warga dan mencegah kehancuran lebih luas."),
        ("Fajar baru", f"{pilot} berdiri di samping {robot}. Ancaman utama berakhir, tetapi sinyal baru muncul dari luar angkasa.")
    ]
    scenes = []
    for i in range(count):
        heading, beat = beats[i]
        # Each scene is approximately one minute; total target is 30 minutes.
        scene_no = i + 1
        prompt = (
            f"Live-action cinematic science-fiction mecha film, original robot design named {robot}, "
            f"pilot {pilot}, setting {setting}. Scene: {beat} "
            f"Photorealistic practical-looking metal armor, realistic scale, physically plausible motion, "
            f"cinematic lighting, detailed environment, dramatic camera movement, coherent geography, "
            f"natural human acting, high production value. Tone: {tone}. "
            f"Do not include subtitles, logos, watermarks, or existing franchise insignia. "
            f"Keep character, robot silhouette, colors, and proportions consistent with previous scenes."
        )
        if language == "Indonesia":
            dialogue = f'{pilot}: "Kita belum boleh menyerah. Lindungi semua orang!"'
        else:
            dialogue = f'{pilot}: "We cannot give up. Protect everyone!"'
        scenes.append({
            "scene": scene_no,
            "duration_seconds": 60,
            "heading": heading,
            "story": beat,
            "visual_prompt": prompt,
            "dialogue": dialogue,
            "camera": "Wide establishing shot, medium character shot, then controlled close-up; smooth cinematic movement."
        })
    return scenes

if generate:
    scenes = build_scenes(film_title, pilot_name, robot_name, enemy_name, setting, tone, scene_count, language)
    project = {
        "title": film_title,
        "target_duration_minutes": 30,
        "style": "Live action",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "characters": {"pilot": pilot_name, "hero_robot": robot_name, "enemy": enemy_name},
        "setting": setting,
        "scenes": scenes
    }
    st.session_state["project"] = project

if "project" in st.session_state:
    project = st.session_state["project"]
    st.success(f"Konsep film berhasil dibuat: {project['title']}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Target durasi", "30 menit")
    c2.metric("Jumlah adegan", len(project["scenes"]))
    c3.metric("Gaya", "Live action")
    st.subheader("Ringkasan proyek")
    st.write(f"**Pilot:** {project['characters']['pilot']}  |  **Robot:** {project['characters']['hero_robot']}  |  **Musuh:** {project['characters']['enemy']}")
    st.write(f"**Dunia cerita:** {project['setting']}")
    st.divider()
    st.subheader("Storyboard dan prompt adegan")
    for scene in project["scenes"]:
        with st.expander(f"Adegan {scene['scene']:02d} — {scene['heading']} (±1 menit)"):
            st.write(scene["story"])
            st.markdown("**Prompt video:**")
            st.code(scene["visual_prompt"], language="text")
            st.markdown("**Dialog contoh:**")
            st.write(scene["dialogue"])
            st.markdown("**Arahan kamera:**")
            st.write(scene["camera"])
    plain = [project["title"], "=" * len(project["title"]), "Target: 30 menit | Gaya: live action", ""]
    for s in project["scenes"]:
        plain += [
            f"ADEGAN {s['scene']:02d}: {s['heading']} (±1 menit)",
            s["story"], f"Dialog: {s['dialogue']}",
            f"Prompt: {s['visual_prompt']}", f"Kamera: {s['camera']}", ""
        ]
    st.download_button("⬇️ Unduh naskah dan prompt (.txt)", "\n".join(plain),
                       file_name="naskah_mecha_film.txt", mime="text/plain")
    st.download_button("⬇️ Unduh data proyek (.json)", json.dumps(project, ensure_ascii=False, indent=2),
                       file_name="proyek_mecha_film.json", mime="application/json")
else:
    st.subheader("Mulai membuat film")
    st.write("Isi pengaturan di panel kiri, lalu tekan **BUAT FILM OTOMATIS**.")
    st.markdown("""
    **Yang sudah tersedia pada versi pertama**
    - Generator konsep cerita 30 menit.
    - 10–30 adegan dengan alur berurutan.
    - Prompt visual live-action untuk tiap adegan.
    - Dialog contoh dan arahan kamera.
    - Ekspor naskah TXT dan data proyek JSON.
    """)

st.divider()
st.caption("AI Mecha Movie Studio — prototipe pra-produksi gratis. Hasil cerita dan prompt perlu ditinjau sebelum produksi.")
