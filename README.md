# 🍳 Dapur Data: Advanced Data Analyst

> Sistem belajar mandiri **Tasya** untuk menjadi **Advanced Data Analyst**: dari Python dasar sampai SQL lanjut, statistik, business analytics, Power BI, dan AI, dengan bukti di setiap langkah.
>
> 🤖 **Berjalan penuh di Antigravity**: mentor otomatis aktif saat folder repo dibuka sebagai workspace, dan semua alat praktik punya versi gratis.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📍 Progres saat ini

Lihat dashboard yang dibuat otomatis dari state: [`state/dashboard.md`](state/dashboard.md).

## 📖 Tentang

Repo ini adalah **sumber kebenaran** sebuah sistem belajar yang dijalankan bersama mentor AI di **Antigravity** (`AGENTS.md`, hook `SessionStart` di `.agents/hooks.json`, dan 3 skill modular di `.agents/skills/`). Mentor mengajar, membaca file latihan lokal (read-only), dan menguji; progres dicatat di file, bukan di ingatan AI, dan hanya berubah lewat bukti yang lolos pemeriksaan script.

Temanya **dapur**: setiap fase adalah satu bagian dapur, setiap materi adalah satu **resep**, ujian adalah **mencicip**, dan setiap fase yang lulus menaikkan **pangkat**, dari Trainee Dapur sampai **Head Chef**.

## ⚙️ Cara kerja

```text
Belajar & ujian bersama Mentor di Antigravity
        ↓
Mentor menampilkan Evidence Entry (bukti, satu blok YAML)
        ↓
Tasya menyetujui → Mentor menjalankan tools/simpan.py
        ↓
tools/progress.py memeriksa terhadap rubrik → state.yaml + dashboard diperbarui → commit & push ke GitHub
        ↓
Mentor langsung membaca state lokal terbaru untuk resep berikutnya
```

## 🗺️ Roadmap: 8 fase

| Fase | Isi | Portfolio |
|---|---|---|
| 🥚 0 | Python Dasar | Buku Resep Digital (CLI) |
| 🥕 1 | Pandas & Visualisasi Dasar | Laporan EDA |
| 🔪 2 | Advanced SQL & Data Modeling | Studi Kasus SQL |
| 🍲 3 | Data Wrangling & Otomasi | Pipeline Data End-to-End |
| ⚖️ 4 | Statistik untuk Analis | Analisis A/B Test |
| 🛒 5 | Business & Product Analytics | Studi Kasus E-commerce |
| 🍽️ 6 | BI & Data Storytelling | Dashboard Power BI |
| ✨ 7 | AI-Augmented Analytics | Capstone End-to-End |

Rinciannya di [`system/02_roadmap.md`](system/02_roadmap.md) dan [`system/09_kurikulum.md`](system/09_kurikulum.md).

## 🏅 Status resep

🥄 Siap Dicicip (Learned) → 🍽️ Tersaji (Validated) → 📖 Resep Hafal (Retained) → ⭐ Signature Dish (Mastered). Syaratnya di [`system/03_rubrik_validasi.md`](system/03_rubrik_validasi.md).

## 🚀 Mulai

> 📘 **Tasya, mulai dari [`PANDUAN.md`](PANDUAN.md)**: panduan lengkap dari nol sampai belajar sehari-hari.

1. Ikuti [`docs/panduan_mulai.md`](docs/panduan_mulai.md): pasang Python, Git, dan VS Code, lalu jalankan **`Setup Awal.bat`** (jika baru pertama kali).
2. Buka folder repo ini sebagai workspace di Antigravity (lihat [`docs/panduan_antigravity.md`](docs/panduan_antigravity.md)).
3. Di chat Antigravity, ketik `cek progres`, lalu `lanjut`.

## 📂 Struktur

```text
advanced-data-analyst-workflow/
├── AGENTS.md            aturan utama mentor Antigravity (workspace-scoped)
├── .agents/             hook SessionStart & 3 skill modular (mentor-progres, mentor-materi, mentor-evaluasi)
├── PANDUAN.md           panduan lengkap untuk Tasya
├── Setup Awal.bat       dijalankan sekali di awal
├── Simpan Progres.bat   cadangan manual untuk menyimpan Evidence Entry dari clipboard
├── system/              konstitusi, roadmap, rubrik, protokol, dan kurikulum
├── state/               state.yaml · dashboard.md · evidence/
├── latihan/             notebook dan file latihan per fase
├── portfolio/           proyek portfolio, satu folder per proyek
├── data/                bank dataset sintetis bersama (katalog: data/README.md)
├── tools/               progress.py, simpan.py, cek_notebook.py, buat_dataset.py, dan pendukung
├── tests/               tes otomatis & uji konsistensi
└── docs/                panduan Antigravity, sumber riset, changelog, arsip_chatgpt/
```

## 🛠️ Perintah (untuk yang suka terminal)

```powershell
python tools\simpan.py --berkas entri.yaml  # jalur utama Antigravity (setelah disetujui)
python tools\simpan.py                     # sama dengan klik dua kali Simpan Progres.bat
python tools\progress.py check             # periksa konsistensi state
python tools\progress.py dashboard         # tampilkan dashboard
python tools\progress.py due               # daftar resep siap review (★ prioritas)
python tools\progress.py cakupan <id>      # daftar item Wajib resep untuk kolom cakupan:
python tools\progress.py statistik         # tren skor, rata-rata, & konsep lemah
python tools\cek_notebook.py               # jalankan ulang notebook bukti format baru
python tools\buat_dataset.py               # bangun ulang bank dataset sintetis di data/
python -m unittest discover -s tests       # jalankan tes
```

## 📜 Lisensi

MIT. Lihat [`LICENSE`](LICENSE).
