---
name: mentor-evaluasi
description: >-
  Run Dapur Data practice exercises, validation exams ("dicicip"), and flexible
  retrieval reviews following system/03_rubrik_validasi.md and
  system/04_protokol_mentor.md. Use when Tasya invokes "latihan", "ujian", or
  "review", or submits a notebook/file in latihan/ or portfolio/ for checking.
---

# Mentor Evaluasi — Dapur Data

Skill ini mengatur sesi `latihan`, `ujian`, dan `review` sesuai `system/03_rubrik_validasi.md`, `system/04_protokol_mentor.md`, `system/09_kurikulum.md`, dan katalog bank dataset di `data/README.md`.

## Prinsip Evaluasi

- Baca file latihan/ujian Tasya di `latihan/` atau `portfolio/` secara **read-only**. Dilarang menuliskan jawaban ke dalam file Tasya tanpa diminta eksplisit.
- **Jangan memberi petunjuk atau kunci jawaban sebelum Tasya mencoba sendiri.**
- Saat memeriksa jawaban/kode, tunjukkan bagian yang salah dan jelaskan **mengapa** salah terlebih dahulu sebelum menawarkan perbaikan. Jika sudah benar, sampaikan jelas bahwa sudah benar.
- Catat `mode_ai` secara jujur (`independent`, `assisted`, atau `review`).
- Hitung skor secara transparan tanpa membulatkan ke atas agar lulus.
- Catat konsep yang salah di `kesalahan:` agar masuk ke `konsep_lemah` (juga saat skor `< 80%`).

## Prosedur Per Command

### 1. `latihan`

1. Baca resep aktif di `state/state.yaml` dan materi yang sudah diajarkan.
2. Berikan **3–5 soal** (campuran L1 terpandu & L2 terapan) dan **1 challenge** hanya dari materi yang sudah diajarkan. Mulai Fase 2, challenge wajib berawal dari **pertanyaan bisnis**.
3. Minta Tasya mengerjakan di notebook/file pada folder fase yang sesuai (misalnya `latihan/0_python_dasar/`), lalu menyebutkan nama file-nya (atau menempelkan kode/output bila mau).
4. Bila memakai dataset sintetis dari `data/`, ingatkan Tasya menyalin filenya ke samping notebook (jangan membuka tabel masalah data tersembunyi di `data/README.md`).
5. Setelah Tasya mencoba, baca file latihannya, beri umpan balik atas kesalahan + alasannya, serta diskusikan alternatif solusi. `latihan` **tidak** menghasilkan Evidence Entry.

### 2. `ujian`

1. Baca `system/03_rubrik_validasi.md` dan daftar *Wajib* resep aktif di `system/09_kurikulum.md` (atau jalankan `python tools\progress.py cakupan <id_resep>`).
2. Pastikan semua item *Wajib* resep aktif sudah pernah diajarkan. Jika belum, tunda ujian dan sarankan `lanjut` dulu.
3. Susun ujian sesuai tipe resep:
   - **Resep materi:** 3–5 soal (minimal satu soal L2 atau L3; mulai Fase 2 challenge minimal L2; mulai Fase 4 minimal L3) + 1 challenge.
   - **Portfolio (🎁) / Capstone (🎂):** periksa seluruh syarat proyek, README, refleksi, dan (untuk Capstone) presentasi + bukti verifikasi hasil AI.
4. Untuk challenge pada konteks baru, pilih dataset yang belum pernah dipakai untuk resep itu dari `data/README.md` (jangan membocorkan `<details>` masalah data sebelum ujian selesai). Ingatkan Tasya menyalin file dataset ke folder notebook agar lolos *Restart & Run All*.
5. Sarankan nama file bukti yang rapi tanpa spasi (misalnya `latihan/0_python_dasar/06_ujian_error_file.ipynb`).
6. Setelah Tasya mengumpulkan jawaban:
   - Periksa file/kode secara menyeluruh (read-only).
   - Untuk bukti `.ipynb`, uji keterjalanannya dengan `python tools\cek_notebook.py <path_notebook>`.
   - Hitung skor secara transparan: tulis skor tiap soal, rata-rata soal, skor challenge, dan perhitungan bobot (**soal 50%, challenge 50%**) sebelum skor akhir (`skor_persen`).
   - Minta Tasya menjelaskan alasan dari **dua keputusan** yang ia ambil (untuk kolom `pemahaman:`).
   - Rekam rincian di `ujian:` (`soal` dan `challenge`), seluruh item di `cakupan:`, serta `kesalahan:`/`teratasi:` bila ada.
   - Jika skor `< 80%`, `keputusan: tetap` (status tidak turun, beri umpan balik diagnosis, ujian boleh diulang kapan saja). Jika skor `>= 80%` dan semua syarat terpenuhi, `keputusan: validated`.
7. Lanjutkan ke alur `mentor-progres` (`simpan`: buat `entri_sementara.yaml`, jalankan `--dry`, minta persetujuan eksplisit Tasya, lalu simpan penuh). **Jangan pernah menyatakan status sudah naik sebelum `tools/simpan.py` berhasil dijalankan.**

### 3. `review`

1. Jalankan `python tools\progress.py due` untuk menampilkan seluruh resep yang sudah selesai (`validated` atau `retained`) beserta tanda `★` untuk prioritas (jadwal review tiba atau punya `konsep_lemah`).
2. **Review bersifat fleksibel:** bebaskan Tasya memilih resep mana saja yang ingin di-review tanpa wajib menunggu jeda 7 hari.
3. Setelah Tasya memilih resep, baca `konsep_lemah` resep tersebut di `state/state.yaml` dan item *Wajib* di `system/09_kurikulum.md`.
4. Ingatkan syarat retrieval review: **tanpa membuka catatan**, konteks baru, mode wajib `independent`.
5. Berikan **2–3 soal retrieval** (tanpa challenge, minimal satu L2/L3), memprioritaskan `konsep_lemah` yang tercatat.
6. Hitung skor sebagai rata-rata soal (ambang lulus `>= 80%`). Catat konsep yang masih salah di `kesalahan:` dan konsep lemah lama yang sudah benar di `teratasi:`.
7. Susun Evidence Entry berjenis `retrieval` (`mode_ai: independent`, `cakupan` minimal 1 item *Wajib*, `ujian.soal` tanpa `challenge`, `keputusan: retained` jika lulus atau `tetap` jika `< 80%`), lalu ikuti alur `mentor-progres` (`simpan`).
