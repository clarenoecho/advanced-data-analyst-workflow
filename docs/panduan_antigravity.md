# 🤖 Panduan Mentor di Antigravity (Dapur Data v2.1)

Sejak versi 2.0, sistem belajar **Dapur Data: Advanced Data Analyst** berjalan langsung di **Antigravity**. Tidak ada lagi file aturan yang perlu diunggah manual, tidak ada batas unggah file harian, dan mentor bisa langsung membaca file notebook/kode latihanmu di laptop. Mulai v2.1, sesi baru otomatis mendapat ringkasan posisi lewat hook `SessionStart`, skill dipecah menjadi 3 modul fokus, validasi memeriksa `cakupan` + rekaman `ujian` + notebook bukti, review bersifat fleksibel, dan tersedia bank dataset sintetis di `data/`.

---

## 1. Cara Menjalankan Dapur Data di Antigravity

1. Buka aplikasi **Antigravity**.
2. Buka folder repo ini sebagai **Active Workspace**:
   ```text
   C:\WORKSPACE\00_Learning_Room\learning system\advanced-data-analyst-workflow
   ```
3. Begitu folder ini dibuka sebagai workspace, Antigravity otomatis membaca:
   - [`AGENTS.md`](../AGENTS.md) — aturan utama mentor Dapur Data, hierarki dokumen, dan batas integritas.
   - [`.agents/hooks.json`](../.agents/hooks.json) & [`.agents/hooks/session_start.py`](../.agents/hooks/session_start.py) — hook `SessionStart` yang otomatis menyuntikkan ringkasan posisi resep aktif, prioritas review, dan konsep lemah saat membuka chat baru.
   - 3 skill modular di `.agents/skills/`:
     - [`mentor-progres`](../.agents/skills/mentor-progres/SKILL.md) (`cek progres`, `simpan`)
     - [`mentor-materi`](../.agents/skills/mentor-materi/SKILL.md) (`lanjut`, `bingung`, `teruskan`)
     - [`mentor-evaluasi`](../.agents/skills/mentor-evaluasi/SKILL.md) (`latihan`, `ujian`, `review`)
4. Mulai percakapan baru di dalam workspace tersebut dan ketik:
   ```text
   cek progres
   ```

---

## 2. Apa yang Berubah Dibanding Versi ChatGPT Free?

| Aspek | Dulu (ChatGPT Free) | Sekarang (Antigravity) |
|---|---|---|
| Aturan & kurikulum | Harus unggah `paket_project/` manual | Otomatis dibaca dari `AGENTS.md`, `.agents/`, dan `system/` |
| Membaca progres | Ambil dari URL GitHub (ada jeda cache ±5 menit) atau `Salin Dashboard.bat` | Langsung membaca `state/state.yaml` dan `state/dashboard.md` lokal |
| Pemeriksaan latihan/ujian | Harus copy-paste kode & output ke chat | Cukup sebutkan nama file di `latihan/` atau `portfolio/` (mentor baca read-only) |
| Simpan progres | Salin YAML → klik dua kali `Simpan Progres.bat` | Mentor tampilkan YAML → kamu setuju → mentor jalankan `tools/simpan.py` (commit + push ke GitHub) |

*(Jalur manual `Simpan Progres.bat` tetap tersedia jika sewaktu-waktu ingin dipakai sendiri.)*

---

## 3. Alur Belajar Harian

```text
cek progres  →  lanjut (1–3 subtopik)  →  latihan  →  ujian  →  setujui YAML  →  auto simpan & push
```

### Daftar Command

| Ketik | Fungsi |
|---|---|
| `cek progres` | Menampilkan `state/dashboard.md` apa adanya & daftar resep siap review (`★` prioritas) |
| `lanjut` | Mempelajari 2–3 subtopik (atau 1–2 subtopik di Fase 0) dari resep aktif |
| `latihan` | 3–5 soal + 1 challenge pemanasan dari materi yang sudah diajarkan (tanpa Evidence Entry) |
| `ujian` | Ujian resmi ("dicicip") sesuai rubrik validasi (`cakupan` + `ujian` + cek notebook), lalu penyusunan Evidence Entry |
| `review` | Retrieval review fleksibel (kapan saja, 2–3 soal tanpa catatan, konteks baru, mode `independent`) |
| `simpan` | Merangkum sesi, simulasi `--dry`, menampilkan Evidence Entry, lalu menyimpannya setelah kamu setuju |
| `bingung` | Meminta penjelasan ulang yang lebih sederhana dengan analogi atau langkah lebih kecil |
| `teruskan` | Melanjutkan materi jika penjelasan sebelumnya dibagi per subtopik |

---

## 4. Pemeriksaan File & Penyimpanan Progres

### Pemeriksaan File (Read-Only)
- Simpan pekerjaanmu di folder fase yang sesuai (misalnya `latihan/0_python_dasar/05_latihan_fungsi.ipynb`). Hindari spasi di nama file bukti agar rapi.
- Cukup beri tahu mentor nama file-nya (misalnya: *"cek file `latihan/0_python_dasar/latihan fungsi.ipynb`"*).
- Mentor hanya membaca file tersebut untuk mengecek logika, kode, dan outputnya — tidak akan mengubah file latihanmu kecuali kamu memintanya langsung.

### Simpan Progres Semi-Otomatis (Dengan Persetujuanmu)
1. Setelah ujian atau review selesai, mentor menampilkan **blok YAML Evidence Entry utuh** untuk kamu periksa.
2. Pastikan file bukti yang tertulis di kolom `bukti:` sudah kamu simpan (`Ctrl+S`) dengan nama yang sama persis.
3. Balas dengan persetujuan (misalnya: *"oke simpan"* atau *"setuju, lanjut simpan"*).
4. Mentor menjalankan `tools/simpan.py --berkas entri_sementara.yaml` yang otomatis melakukan:
   - `git pull --rebase --autostash`
   - validasi rubrik (`tools/progress.py apply --dry`, termasuk cek `cakupan` dan hitung ulang skor `ujian`)
   - eksekusi ulang notebook bukti (`tools/cek_notebook.py`, jika `nbclient` terpasang)
   - pembaruan `state/state.yaml`, `state/dashboard.md`, dan `state/evidence/`
   - cek konsistensi (`tools/progress.py check`)
   - satu commit berisi file state + file bukti, lalu `git push` ke GitHub
   - menghapus file sementara `entri_sementara.yaml`

---

## 5. Tips Belajar di Antigravity

- **Buka percakapan baru setiap pindah resep** supaya riwayat chat tetap bersih dan fokus pada satu resep.
- **Jangan pernah edit `state/state.yaml` atau `state/dashboard.md` secara manual**; biarkan `tools/simpan.py` / `tools/progress.py` yang menjaganya agar tetap lolos pemeriksaan GitHub Actions.
- **Coba sendiri dulu** sebelum minta petunjuk — sistem ini mengutamakan pemahaman nyata daripada sekadar lolos centang.
