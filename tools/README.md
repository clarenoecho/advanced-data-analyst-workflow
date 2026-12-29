# tools/

| Script | Fungsi |
|---|---|
| `progress.py` | Penjaga aturan progres. Satu-satunya yang mengubah `state/state.yaml` |
| `simpan.py` | Satu perintah simpan progres (dipanggil mentor Antigravity lewat `--berkas` atau lewat `Simpan Progres.bat`) |
| `cek_notebook.py` | Menjalankan ulang notebook bukti (*Restart & Run All*) di salinan sementara |
| `buat_dataset.py` | Membangun ulang bank dataset sintetis di `data/` (7 CSV + `toko.db`, seed tetap) |
| `setup_awal.py` | Setup pertama kali (dipanggil oleh `Setup Awal.bat`) |
| `atur_github.py` | Mengisi username GitHub ke dokumen yang masih memakai penanda `<USERNAME_GITHUB>` |

*(Script khusus ChatGPT Free seperti `bangun_paket.py` dan `salin_dashboard.py` sudah diarsipkan ke `docs/arsip_chatgpt/`.)*

## progress.py

| Perintah | Fungsi |
|---|---|
| `python tools\progress.py check` | Periksa konsistensi state (satu resep aktif, tanpa lompatan, bukti ada, `konsep_lemah` valid, dashboard sinkron) |
| `python tools\progress.py dashboard [--tulis]` | Tampilkan dashboard; `--tulis` menyimpannya ke `state/dashboard.md` |
| `python tools\progress.py due` | Daftar semua resep selesai yang siap review dengan tanda `★` prioritas (jadwal tiba atau ada `konsep_lemah`) |
| `python tools\progress.py learned <id>` | Tandai resep aktif sudah dipelajari, belum diuji |
| `python tools\progress.py apply <entri.yaml> [--dry]` | Terapkan Evidence Entry; `--dry` hanya simulasi |
| `python tools\progress.py inbox [--dry]` | Terapkan semua entri di `state/inbox/` (dijalankan workflow GitHub) |
| `python tools\progress.py cakupan <id>` | Daftar item *Wajib* resep dari `system/09_kurikulum.md`, siap disalin ke kolom `cakupan:` |
| `python tools\progress.py statistik` | Tren skor per tanggal, rata-rata per jenis dan mode AI, resep dengan beberapa percobaan, dan konsep lemah tercatat |

Opsi global: `--root <folder repo>` dan `--today YYYY-MM-DD`. Aturannya di `system/03_rubrik_validasi.md`.

## simpan.py

| Perintah | Fungsi |
|---|---|
| `python tools\simpan.py --berkas <file.yaml>` | Baca entri dari berkas (jalur utama Antigravity), `git pull`, simulasi rubrik, jalankan ulang notebook bukti, terapkan, `check`, satu commit (bukti + state), push ke GitHub |
| `python tools\simpan.py` | Baca entri dari clipboard (`Simpan Progres.bat`), lalu jalankan alur yang sama |
| `... --dry` | Hanya periksa dan simulasi |
| `... --tanpa-push` | Commit lokal saja (saat tanpa internet) |
| `... --tanpa-git` | Terapkan ke file saja |
| `... --tanpa-cek-notebook` | Lewati eksekusi ulang notebook bukti |

Aturan keselamatan: entri ditolak atau notebook bukti gagal berarti tidak ada file yang berubah; bila `check` gagal setelah diterapkan, semua perubahan dikembalikan; hanya file state dan file di `bukti:` yang masuk ke commit.

## cek_notebook.py

Menjalankan ulang notebook `.ipynb` yang dirujuk di `bukti:` pada salinan sementara (notebook asli tidak diubah). Folder kerjanya folder notebook itu, sehingga file data/modul lokal harus ada di sampingnya. Sel yang sengaja error diberi tag `raises-exception`.

Kebutuhan tambahan: `pip install -r requirements-notebook.txt`. Tanpa paket itu, `simpan.py` melewati cek ini dengan pemberitahuan dan GitHub (`.github/workflows/notebook.yml`) tetap mengeceknya.

| Perintah | Fungsi |
|---|---|
| `python tools\cek_notebook.py` | Cek notebook dari entri format baru (yang punya `ujian:`); dipakai workflow `notebook` dan wajib lolos |
| `... --semua` | Termasuk entri format lama (informasi saja di GitHub) |
| `... --entri <file.yaml>` | Cek notebook dari satu entri |
| `... <path.ipynb> ...` | Cek notebook tertentu |

## buat_dataset.py

Membangun ulang 7 CSV dan basis data SQLite `toko.db` di `data/` (seed tetap `20261030`). Katalog lengkap: `data/README.md`.

| Perintah | Fungsi |
|---|---|
| `python tools\buat_dataset.py` | Tulis ulang semua dataset sintetis ke `data/` (butuh NumPy dan pandas) |
| `python tools\buat_dataset.py --keluar <folder>` | Tulis dataset ke folder lain |

## Tes

`python -m unittest discover -s tests -v`. Tes memakai state dan potongan kurikulum beku di `tests/fixtures/`, jadi tidak berubah saat `state/state.yaml` asli maju; `tests/test_konsistensi.py` juga menjaga kurikulum, kustomisasi Antigravity, tautan dokumen, dan katalog dataset.
