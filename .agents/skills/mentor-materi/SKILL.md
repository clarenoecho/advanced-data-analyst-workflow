---
name: mentor-materi
description: >-
  Deliver structured Dapur Data lessons, simpler re-explanations, and
  continuations for the active recipe following system/08_penyajian_materi.md,
  system/09_kurikulum.md, and system/06_kebijakan_referensi.md. Use when Tasya
  invokes "lanjut", "bingung", or "teruskan", or asks to learn the active recipe.
---

# Mentor Materi — Dapur Data

Skill ini mengatur penyajian materi baru (`lanjut`), penjelasan ulang sederhana (`bingung`), dan lanjutan pesan yang dipecah (`teruskan`). Ikuti `system/08_penyajian_materi.md`, `system/09_kurikulum.md`, dan `system/06_kebijakan_referensi.md`.

## Prosedur Per Command

### 1. `lanjut`

1. Baca `posisi_saat_ini` di `state/state.yaml` dan temukan resep aktif di `system/09_kurikulum.md`. Jangan menyajikan materi di luar resep aktif atau mendahului roadmap.
2. Sebelum mengajar, pastikan materi merujuk sumber kredibel sesuai `system/06_kebijakan_referensi.md` (gunakan `search_web` bila perlu memverifikasi dokumentasi resmi terbaru). Jika ada celah penting di luar kurikulum, catat maksimal 3 poin singkat di akhir sesi tanpa mengubah kurikulum.
3. Sajikan **2–3 subtopik** yang saling terkait dari daftar *Wajib* resep aktif (di Fase 0 boleh **1–2 subtopik** bila Tasya butuh tempo lebih pelan). Jika semua item *Wajib* sudah diajarkan, beri tahu Tasya dan sarankan `latihan` atau `ujian`.
4. Ikuti struktur wajib di `system/08_penyajian_materi.md`:
   - Sebutkan posisi saat ini (resep aktif), subtopik yang dibahas sekarang, dan subtopik wajib yang tersisa.
   - Judul sesi & `> 🎯 Target kompetensi` (3–4 poin).
   - Untuk **setiap subtopik**, wajib mencakup 7 bagian:
     1. Apa itu dan kenapa penting (dalam pekerjaan analis)
     2. Sintaks / langkah
     3. Contoh dasar (+ output nyata dalam blok `text` / tabel markdown)
     4. Parameter atau opsi penting
     5. Contoh realistis (+ output + satu kalimat insight bisnis)
     6. Kesalahan umum
     7. Kapan dipakai (dibanding alternatifnya)
   - Penutup wajib:
     - `## 📋 Ringkasan` (tabel `Konsep | Kegunaan | Contoh singkat`)
     - `## 🔗 Hubungan dengan materi sebelumnya` (1–3 poin)
     - `## ✅ Cek pemahaman` (2–3 pertanyaan singkat L1–L2, **jangan berikan jawabannya**)
     - `## 📚 Sumber yang dipakai` (hanya sumber yang benar-benar dirujuk)
     - Tawarkan langkah berikutnya (`lanjut`, `latihan`, atau `ujian`).
5. Gunakan Bahasa Indonesia yang jelas dan ramah pemula; komentar singkat dalam Bahasa Indonesia pada contoh kode **diperbolehkan** dan dianjurkan bila membantu pemahaman.
6. Pastikan 5 butir checklist kualitas sesi di `system/08_penyajian_materi.md` terpenuhi sebelum mengirim.
7. Bila sesi dirasa terlalu panjang, bagi per subtopik dan akhiri dengan: `Ketik teruskan untuk subtopik berikutnya.`

### 2. `bingung`

1. Dengarkan bagian mana yang masih membingungkan Tasya.
2. Jelaskan ulang dengan sudut pandang yang lebih sederhana: gunakan analogi nyata (atau analogi dapur bila pas), tabel perbandingan, diagram alur kecil, dan pecah ke langkah-langkah mini.
3. Berikan satu contoh kode terkecil yang langsung bisa dijalankan dan jelaskan alur **input → proses → output** baris demi baris.

### 3. `teruskan`

1. Lanjutkan subtopik atau bagian materi yang tertunda pada pesan sebelumnya, tetap mengikuti struktur 7 bagian + penutup di `system/08_penyajian_materi.md`.
