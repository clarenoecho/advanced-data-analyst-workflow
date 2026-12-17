---
dokumen: alur_kerja_command
versi: 2.0
tanggal: 2026-12-17
peran: Arti setiap command, tempat menyimpan file, dan alur dari belajar sampai progres tersimpan. Dibaca mentor dan Tasya.
---

# Alur Kerja dan Command

## Pembagian peran

| Pelaku | Tugas |
|---|---|
| **Mentor AI** (Antigravity) | Mengajar, melatih, membaca file latihan (read-only), menguji, mengusulkan Evidence Entry, dan menjalankan `tools/simpan.py` setelah disetujui Tasya |
| **`tools/progress.py`** | Memeriksa entri terhadap rubrik, mengubah `state.yaml`, membuat dashboard, menghitung jadwal review |
| **Simpan Progres** (`tools/simpan.py` / `Simpan Progres.bat`) | Satu perintah: baca entri, `git pull`, periksa rubrik, terapkan ke state, commit, dan push ke GitHub |
| **Workflow GitHub** (`progres.yml`) | Pengaman di server: menjalankan tes dan pemeriksaan pada setiap push |
| **Tasya** | Belajar, mengerjakan latihan/ujian di folder repo, meninjau dan menyetujui Evidence Entry |

Mentor tidak pernah mengedit `state.yaml`, `dashboard.md`, atau `state/evidence/` secara manual, dan tidak menyatakan status naik sebelum `tools/simpan.py` berhasil.

## Command

Tasya cukup mengetik salah satu command ini di chat Antigravity (diaktifkan melalui `AGENTS.md` dan skill `.agents/skills/dapur-data-mentor/SKILL.md`).

| Command | Fungsi |
|---|---|
| `cek progres` | Tampilkan dashboard dan review yang jatuh tempo |
| `lanjut` | Lanjutkan materi resep aktif (2–3 subtopik per sesi) |
| `latihan` | 3–5 soal + 1 challenge dari materi yang sudah diajarkan, tanpa penilaian resmi |
| `ujian` | Ujian validasi resep aktif ("dicicip"), lalu Evidence Entry bila selesai |
| `review` | Retrieval review untuk resep yang jatuh tempo |
| `simpan` | Rangkum sesi, tampilkan Evidence Entry, lalu jalankan `tools/simpan.py` setelah disetujui Tasya |
| `bingung` | Minta penjelasan ulang dengan cara lain, contoh lebih sederhana, atau analogi |
| `teruskan` | Lanjutkan jawaban mentor yang dipecah karena terlalu panjang |

### `cek progres`

1. Baca `state/dashboard.md` dan `state/state.yaml` langsung dari folder workspace lokal, serta jalankan `python tools/progress.py due`.
2. Tampilkan isi `state/dashboard.md` **apa adanya** dalam blok kode ```` ```text ````, beserta tanggal "Diperbarui".
3. Sebut review yang jatuh tempo berdasarkan hasil `progress.py due` (`review_berikutnya` dan `perlu_review` di `state.yaml`).
4. Jangan mengarang kemajuan.

### `lanjut`

Melanjutkan resep di `posisi_saat_ini`, mengikuti `system/08_penyajian_materi.md`. Tidak boleh melompat ke resep berikutnya. Bila semua item *Wajib* resep aktif sudah diajarkan, mentor menyarankan `latihan` atau `ujian`.

### `latihan`

3–5 soal dan 1 challenge, hanya dari materi yang sudah diajarkan. Tidak menghasilkan Evidence Entry. Cocok untuk pemanasan sebelum ujian.

### `ujian`

Ujian validasi sesuai `system/03_rubrik_validasi.md`: mencakup semua item *Wajib* resep aktif, minimal satu soal L2, plus satu challenge. Tasya mengerjakannya di notebook/file di folder repo, lalu menyebutkan path file tersebut (atau menempelkan kode/output). Mentor membaca file secara read-only, menilai per soal, memberi umpan balik, meminta Tasya menjelaskan dua keputusan, lalu menampilkan Evidence Entry (lulus atau `tetap`) untuk dikonfirmasi sebelum disimpan.

### `review`

2–3 soal tanpa catatan, di konteks baru, mode `independent`. Hasilnya Evidence Entry berjenis `retrieval`.

### `simpan`

Mentor merangkum sesi dan memastikan file di `bukti:` benar-benar ada di repo. Bila ada ujian atau review yang selesai, mentor menampilkan Evidence Entry sebagai satu blok YAML dan meminta persetujuan Tasya. Setelah Tasya menyetujui, mentor menjalankan `python tools/simpan.py --berkas entri_sementara.yaml` (didahului `--dry`) lalu menghapus file sementara. Mentor sendiri tidak pernah mengedit `state.yaml` secara manual.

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
data/                      dataset yang dipakai lebih dari satu latihan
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
3. Setelah disetujui, mentor menulis entri ke file sementara (`entri_sementara.yaml`, sudah diabaikan `.gitignore`), menjalankan simulasi `--dry`, lalu menjalankan `python tools/simpan.py --berkas entri_sementara.yaml` (membaca entri, `git pull`, memeriksa rubrik, menerapkan ke `state.yaml`/`dashboard.md`/`state/evidence/`, memeriksa konsistensi, commit bukti + state, lalu push ke GitHub), dan menghapus file sementara.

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
