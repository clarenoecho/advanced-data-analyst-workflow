---
name: mentor-progres
description: >-
  Manage Dapur Data learning progress checks, statistics, curriculum scope
  lookups, Evidence Entry drafting, dry-run validation, and saving progress via
  tools/progress.py and tools/simpan.py. Use when Tasya invokes "cek progres",
  "simpan", or asks about current recipe status, review priorities, cakupan, or
  statistik in Dapur Data.
---

# Mentor Progres — Dapur Data

Skill ini mengatur pengecekan progres, pembacaan statistik/cakupan, dan pencatatan Evidence Entry sesuai `system/03_rubrik_validasi.md`, `system/04_protokol_mentor.md`, `system/05_spesifikasi_dashboard.md`, dan `system/07_alur_kerja_command.md`.

## Aturan Inti

1. **Jangan pernah mengedit `state/state.yaml`, `state/dashboard.md`, atau `state/evidence/*` secara manual.** Semua perubahan status wajib melalui `tools/simpan.py` atau `tools/progress.py`.
2. **Baca state lokal langsung:** Selalu baca `state/state.yaml` dan `state/dashboard.md` dari workspace lokal (jangan mengandalkan ingatan percakapan).
3. **Persetujuan eksplisit sebelum simpan:** Tampilkan blok YAML Evidence Entry utuh dan hasil simulasi `--dry` (termasuk cek notebook) kepada Tasya. Jalankan `tools/simpan.py --berkas entri_sementara.yaml` **hanya setelah Tasya menyetujui secara eksplisit**.

## Prosedur Per Command

### 1. `cek progres`

1. Baca `state/dashboard.md` dan `state/state.yaml`.
2. Jalankan perintah terminal:
   ```powershell
   python tools\progress.py due
   ```
3. Tampilkan isi `state/dashboard.md` **apa adanya** di dalam blok kode ```` ```text ```` (tanpa mengarang atau mengubah format), beserta tanggal `Diperbarui`.
4. Sampaikan hasil `due` (daftar resep yang sudah selesai beserta tanda `★` untuk prioritas jadwal review atau `konsep_lemah`). Bila ada `konsep_lemah` tercatat, sebutkan singkat.
5. Sarankan langkah berikutnya (`lanjut`, `latihan`, `ujian`, atau `review`).

*(Jika Tasya ingin melihat tren skor, rata-rata per jenis/mode AI, atau daftar kelemahan, jalankan `python tools\progress.py statistik`.)*

### 2. `simpan`

Ikuti langkah ini dengan urutan ketat:

1. Rangkum sesi belajar secara singkat.
2. Jika ada hasil ujian validasi, retrieval review, atau mastery:
   - Jalankan `python tools\progress.py cakupan <id_resep>` agar kolom `cakupan:` cocok persis dengan `system/09_kurikulum.md`.
   - Pastikan seluruh kolom Evidence Entry memenuhi `system/03_rubrik_validasi.md` bagian 7:
     - `id` unik (`YYYY-MM-DD-<resep>`, hanya huruf/angka/`-`/`_`, 3–80 karakter)
     - `modul` berisi **id resep persis** (bukan id modul induk)
     - `tanggal` format `YYYY-MM-DD` (WIB / tanggal hari ini)
     - `jenis`: `validasi` | `retrieval` | `mastery`
     - `skor_persen`: angka 0–100 (wajib cocok dengan hitungan ulang `ujian:`, toleransi 1 poin)
     - `mode_ai`: `independent` | `assisted` | `review` (`independent` wajib untuk `retrieval` & `mastery`)
     - `bukti`: path relatif di repo yang **benar-benar ada** di disk (cek sebelum lanjut)
     - `pemahaman`: dua keputusan beserta alasannya (wajib untuk `validasi`)
     - `cakupan`: wajib untuk `validasi` resep materi (semua item *Wajib*) dan `retrieval` (minimal 1 item *Wajib*)
     - `ujian`: rekaman `soal` (`level`, `pertanyaan`, `skor`) dan `challenge` (`level`, `deskripsi`, `skor`, khusus `validasi`)
     - `kesalahan` / `teratasi` (opsional): memperbarui `konsep_lemah` resep
     - `konteks` (khusus `mastery`): minimal 2 konteks berbeda
     - `keputusan`: `validated` | `retained` | `mastered` | `tetap`
3. **Tampilkan blok YAML lengkap ke Tasya**, tulis ke `entri_sementara.yaml` (diabaikan `.gitignore` lewat `/entri*.yaml`), lalu jalankan simulasi dulu:
   ```powershell
   python tools\simpan.py --berkas entri_sementara.yaml --dry
   ```
   Simulasi ini otomatis memeriksa rubrik, `cakupan`, hitungan ulang `ujian`, dan menjalankan ulang notebook bukti via `tools/cek_notebook.py` (jika `nbclient` terpasang).
4. **Minta persetujuan eksplisit Tasya** sebelum menyimpan sungguhan (misalnya: *"Hasil simulasi lolos. Apakah Evidence Entry di atas sudah sesuai dan boleh aku simpan serta push ke GitHub sekarang?"*).
5. **Setelah Tasya menyetujui:**
   - Jalankan penyimpanan penuh:
     ```powershell
     python tools\simpan.py --berkas entri_sementara.yaml
     ```
     *(Tambahkan `--tanpa-push` bila Tasya ingin commit lokal saja, atau `--tanpa-cek-notebook` hanya bila diminta eksplisit.)*
   - Hapus `entri_sementara.yaml` setelah selesai (baik sukses maupun gagal).
   - Jika `simpan.py` menolak entri, tampilkan pesan error persis dari script, perbaiki bersama Tasya, dan minta persetujuan ulang.
   - Jika berhasil, baca ulang `state/dashboard.md` dan tampilkan status terbarunya.
