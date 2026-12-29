---
dokumen: alur_kerja_command
versi: 2.1
tanggal: 2026-12-22
peran: Arti setiap command, tempat menyimpan file, dan alur dari belajar sampai progres tersimpan. Dibaca mentor dan Tasya.
---

# Alur Kerja dan Command

## Pembagian peran

| Pelaku | Tugas |
|---|---|
| **Mentor AI** (Antigravity) | Mengajar, melatih, membaca file latihan (read-only), menguji, mengusulkan Evidence Entry, dan menjalankan `tools/simpan.py` setelah disetujui Tasya |
| **`tools/progress.py`** | Memeriksa entri terhadap rubrik (`cakupan`, `ujian`, skor), mengubah `state.yaml`, membuat dashboard, menampilkan prioritas review & statistik |
| **`tools/cek_notebook.py`** | Menjalankan ulang notebook bukti (*Restart & Run All*) pada salinan sementara |
| **Simpan Progres** (`tools/simpan.py` / `Simpan Progres.bat`) | Satu perintah: baca entri, `git pull`, periksa rubrik, cek notebook bukti, terapkan ke state, commit, dan push ke GitHub |
| **Workflow GitHub** (`progres.yml`, `notebook.yml`) | Pengaman di server: menjalankan tes, pemeriksaan state, dan eksekusi ulang notebook bukti pada setiap push |
| **Tasya** | Belajar, mengerjakan latihan/ujian di folder repo, meninjau dan menyetujui Evidence Entry |

Mentor tidak pernah mengedit `state.yaml`, `dashboard.md`, atau `state/evidence/` secara manual, dan tidak menyatakan status naik sebelum `tools/simpan.py` berhasil.

## Command

Tasya cukup mengetik salah satu command ini di chat Antigravity (diaktifkan melalui `AGENTS.md`, hook `SessionStart` di `.agents/hooks.json`, dan 3 skill modular di `.agents/skills/`: `mentor-progres`, `mentor-materi`, dan `mentor-evaluasi`).

| Command | Skill | Fungsi |
|---|---|---|
| `cek progres` | `mentor-progres` | Tampilkan dashboard dan daftar resep siap review (`★` prioritas) |
| `lanjut` | `mentor-materi` | Lanjutkan materi resep aktif (2–3 subtopik per sesi) |
| `latihan` | `mentor-evaluasi` | 3–5 soal + 1 challenge dari materi yang sudah diajarkan, tanpa penilaian resmi |
| `ujian` | `mentor-evaluasi` | Ujian validasi resep aktif ("dicicip"), lalu Evidence Entry lengkap bila selesai |
| `review` | `mentor-evaluasi` | Retrieval review fleksibel (kapan saja, tanda `★` prioritas) |
| `simpan` | `mentor-progres` | Rangkum sesi, validasi `--dry`, tampilkan Evidence Entry, lalu jalankan `tools/simpan.py` setelah disetujui Tasya |
| `bingung` | `mentor-materi` | Minta penjelasan ulang dengan cara lain, contoh lebih sederhana, atau analogi |
| `teruskan` | `mentor-materi` | Lanjutkan jawaban mentor yang dipecah karena terlalu panjang |

### `cek progres`

1. Baca `state/dashboard.md` dan `state/state.yaml` langsung dari folder workspace lokal, serta jalankan `python tools/progress.py due`.
2. Tampilkan isi `state/dashboard.md` **apa adanya** dalam blok kode ```` ```text ````, beserta tanggal "Diperbarui".
3. Sampaikan seluruh resep yang sudah selesai dari hasil `progress.py due` beserta tanda `★` prioritas (`review_berikutnya`, `perlu_review`, atau `konsep_lemah`).
4. Jangan mengarang kemajuan.

### `lanjut`

Melanjutkan resep di `posisi_saat_ini`, mengikuti `system/08_penyajian_materi.md`. Tidak boleh melompat ke resep berikutnya. Bila semua item *Wajib* resep aktif sudah diajarkan, mentor menyarankan `latihan` atau `ujian`.

### `latihan`

3–5 soal dan 1 challenge, hanya dari materi yang sudah diajarkan. Tidak menghasilkan Evidence Entry. Cocok untuk pemanasan sebelum ujian.

### `ujian`

Ujian validasi sesuai `system/03_rubrik_validasi.md`: mencakup semua item *Wajib* resep aktif (`cakupan`), minimal satu soal L2/L3, plus satu challenge (`ujian`). Tasya mengerjakannya di notebook/file di folder repo (bila memakai dataset dari `data/`, salin ke samping notebook), lalu menyebutkan path file tersebut. Mentor membaca file secara read-only, menguji keterjalanan notebook dengan `tools/cek_notebook.py`, menilai per soal, meminta Tasya menjelaskan dua keputusan, lalu menampilkan Evidence Entry (lulus atau `tetap`, beserta `kesalahan`/`teratasi` bila ada) untuk dikonfirmasi sebelum disimpan.

### `review`

Retrieval review bersifat **fleksibel**: Tasya boleh memilih resep mana saja yang sudah `validated` atau `retained` tanpa wajib menunggu jeda 7 hari. `progress.py due` menandai prioritas dengan `★`. Terdiri dari 2–3 soal tanpa catatan (tanpa challenge), di konteks baru, memprioritaskan `konsep_lemah`, mode `independent`. Hasilnya Evidence Entry berjenis `retrieval`.

### `simpan`

Mentor merangkum sesi dan memastikan file di `bukti:` benar-benar ada di repo. Bila ada ujian atau review yang selesai, mentor menyusun `entri_sementara.yaml`, menjalankan simulasi `python tools/simpan.py --berkas entri_sementara.yaml --dry` (termasuk cek notebook bukti), menampilkan Evidence Entry sebagai satu blok YAML, dan meminta persetujuan Tasya. Setelah Tasya menyetujui, mentor menjalankan `python tools/simpan.py --berkas entri_sementara.yaml` lalu menghapus file sementara. Mentor sendiri tidak pernah mengedit `state.yaml` secara manual.

## Tempat menyimpan file

Semua pekerjaan disimpan di dalam folder repo supaya bisa menjadi bukti:

```text
latihan/
├── 0_python_dasar/
├── 1_pandas_visualisasi/
├── 2_sql/                 file .sql, notebook, database latihan kecil
├── 3_wrangling_otomasi/
├── 4_statistik/
├── 5_business_analytics/
├── 6_bi_storytelling/     .xlsx, .pbix, tangkapan layar .png, presentasi .pdf
└── 7_ai_analytics/
portfolio/
├── 0_buku_resep_digital/
├── 1_laporan_eda/
└── ...                    satu folder per portfolio, masing-masing dengan README.md
data/                      bank dataset sintetis bersama (katalog: data/README.md)
```

Aturan:

- Nama file tanpa spasi lebih aman (contoh `03_percabangan.ipynb`). Huruf besar-kecil di `bukti:` harus sama persis dengan nama file.
- Jangan memindahkan atau mengganti nama file yang sudah dirujuk di `bukti:` sebuah Evidence Entry.
- File di atas 50 MB jangan disimpan di repo (GitHub menolak file di atas 100 MB). Untuk dataset besar, simpan tautan sumbernya di README dan cukup simpan sampelnya.
- Jangan menyimpan password, API key, atau data pribadi orang lain di repo. API key disimpan di file `.env` (sudah diabaikan git).

## Menyimpan progres

### Jalur utama: Konfirmasi di Antigravity (semi-otomatis)

1. Setelah ujian/review selesai, mentor menampilkan **seluruh** blok YAML Evidence Entry untuk diperiksa Tasya.
2. Tasya memeriksa isi entri dan memastikan file di `bukti:` sudah tersimpan (`Ctrl+S`) dengan nama yang sama persis, lalu memberi persetujuan di chat.
3. Setelah disetujui, mentor menulis entri ke file sementara (`entri_sementara.yaml`, sudah diabaikan `.gitignore`), menjalankan simulasi `--dry`, lalu menjalankan `python tools/simpan.py --berkas entri_sementara.yaml` (membaca entri, `git pull`, memeriksa rubrik & `cakupan`/`ujian`, menjalankan ulang notebook bukti via `tools/cek_notebook.py`, menerapkan ke `state.yaml`/`dashboard.md`/`state/evidence/`, memeriksa konsistensi, commit bukti + state, lalu push ke GitHub), dan menghapus file sementara.

### Jalur alternatif manual: `Simpan Progres.bat`

1. Salin **seluruh** blok YAML Evidence Entry dari chat.
2. Klik dua kali **`Simpan Progres.bat`** di folder repo (atau shortcut-nya di Desktop).

**Jika entri ditolak:** pesan menyebut aturan yang dilanggar dan tidak ada file yang berubah. Perbaiki entrinya bersama mentor, lalu simpan lagi.

**Jika push gagal atau sedang tanpa internet:** progres sudah tersimpan di laptop. Saat online, buka terminal di folder repo dan jalankan `git pull --rebase` lalu `git push`.

### Jalur cadangan: lewat situs GitHub (tanpa Python)

Bila laptop sedang bermasalah: unggah file bukti ke repo lewat situs GitHub, lalu buat file baru `state/inbox/<tanggal>-<resep>.yaml` berisi Evidence Entry, dan commit ke `main`. Workflow GitHub menerapkannya otomatis (lihat `state/inbox/README.md`). Setelah laptop normal kembali, jalankan `git pull` di folder repo.

## Alur singkat

```text
lanjut → latihan → ujian → mentor tampilkan Evidence Entry (YAML)
  → Tasya setuju → mentor jalankan tools/simpan.py (validasi + state + commit + push)
  → mentor baca state lokal terbaru → lanjut ke resep berikutnya
```
