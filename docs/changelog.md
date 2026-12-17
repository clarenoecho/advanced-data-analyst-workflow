# Changelog

Setiap perubahan konstitusi, roadmap, kurikulum, rubrik, atau format dashboard dicatat di sini.

## 2026-12-17 — v2.0: Migrasi Total ke Antigravity

- **Integrasi Workspace Antigravity:** Menambahkan `AGENTS.md` (aturan utama mentor workspace) dan skill `.agents/skills/dapur-data-mentor/SKILL.md` yang memandu seluruh command Dapur Data (`cek progres`, `lanjut`, `latihan`, `ujian`, `review`, `simpan`, `bingung`, `teruskan`).
- **Sumber kebenaran lokal & pembacaan file langsung:** Mentor kini membaca `state/state.yaml`, `state/dashboard.md`, serta file latihan/portfolio langsung di workspace lokal (read-only untuk file latihan; tetap dilarang mengedit `state/` secara manual).
- **Simpan progres semi-otomatis dengan persetujuan:** Setelah ujian/review, mentor menampilkan blok YAML Evidence Entry untuk diperiksa Tasya, lalu menjalankan `tools/simpan.py --berkas entri_sementara.yaml` (didahului `--dry`) hanya setelah Tasya menyetujui. Jalur manual `Simpan Progres.bat` tetap dipertahankan sebagai alternatif.
- **Pembaruan dokumen sistem & panduan:** Memperbarui `system/04_protokol_mentor.md` (v2.0), `system/07_alur_kerja_command.md` (v2.0), `system/08_penyajian_materi.md` (v1.1), `system/02_roadmap.md`, `system/09_kurikulum.md`, `README.md`, `PANDUAN.md`, `docs/panduan_mulai.md`, `.github/workflows/progres.yml`, serta menambahkan `docs/panduan_antigravity.md`.
- **Pembaruan script & tes:** Menyesuaikan `tools/simpan.py`, `tools/setup_awal.py`, `tools/atur_github.py`, `tools/README.md`, dan `tests/test_setup.py` untuk alur kerja Antigravity.
- **Arsip ChatGPT Free:** Memindahkan `docs/panduan_chatgpt_project.md`, `tools/bangun_paket.py`, `tools/salin_dashboard.py`, dan `Salin Dashboard.bat` ke `docs/arsip_chatgpt/`, serta menghapus folder turunan `paket_project/`.

## 2026-10-30 — v1.1: Kompatibel dengan ChatGPT Free

- `PANDUAN.md` di akar repo: panduan lengkap untuk Tasya (setup, ChatGPT Project, belajar harian, simpan progres, membaca dashboard, tips Free, solusi masalah, kamus istilah).

- Paket ChatGPT Project dikurangi menjadi 3 file (rubrik digabung ke `aturan_mentor.md`) supaya muat di kuota unggah Free (sekitar 3 file per hari, 5 file per Project). Instruksi inti ditaruh di awal `aturan_mentor.md` sebagai cadangan kolom Instructions.
- Bagian baru "Mode hemat ChatGPT Free" di protokol mentor: kode dan output ditempel sebagai teks, chat baru setiap resep, jawaban panjang dipecah dengan command `teruskan`, ujian dinilai per soal secara tertulis.
- Alat baru `Salin Dashboard.bat` untuk menempelkan progres bila mentor gagal membuka GitHub.
- Semua alat kurikulum dipastikan gratis: Excel untuk web (Power Query cadangan di Power BI Desktop), AI visual Power BI Desktop (Copilot hanya konsep), Gemini API tingkat gratis untuk Fase 7 (hanya data publik/contoh).

## 2026-10-30 — v1.0: Dapur Data dibuat

- Sistem dibuat untuk Tasya, mengadaptasi mesin progres berbasis bukti dari sistem belajar "Learn AI Workflow".
- Roadmap 8 fase (0–7) Advanced Data Analyst disusun dari riset lowongan dan sertifikasi (lihat `docs/sumber_riset.md`).
- Empat status (Learned, Validated, Retained, Mastered); tidak ada status legacy karena semua dimulai dari nol.
- Tema dapur: resep, mencicip, pangkat brigade dapur dari Trainee Dapur sampai Head Chef.
- Command baru `ujian` dan `bingung`; command `prepare commit` dan `commit progres` diganti satu langkah Simpan Progres.
- Resep opsional boleh divalidasi tanpa menggeser resep aktif.
- Setup pertama kali dengan satu klik (`Setup Awal.bat`).
