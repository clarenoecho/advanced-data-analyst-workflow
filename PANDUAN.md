# 🍳 Panduan Dapur Data untuk Tasya

Halo Tasya! 👋 Panduan ini menemanimu dari nol sampai bisa belajar setiap hari dengan sistem **Dapur Data: Advanced Data Analyst**. Baca berurutan sekali saja. Setelah itu, cukup buka bagian **4. Belajar sehari-hari** setiap kali mau belajar.

> 🤖 Sistem ini berjalan di **Antigravity** (folder repo sebagai workspace aktif), dan semua alat praktik yang dipakai (GitHub, Python, VS Code, SQLite, PostgreSQL, Power BI Desktop, dll.) punya versi **gratis**.

## Daftar isi

1. [Kenalan dulu: sistem ini apa?](#1-kenalan-dulu-sistem-ini-apa)
2. [Persiapan laptop (sekali saja)](#2-persiapan-laptop-sekali-saja)
3. [Menyiapkan mentor di Antigravity (sekali saja)](#3-menyiapkan-mentor-di-antigravity-sekali-saja)
4. [Belajar sehari-hari](#4-belajar-sehari-hari)
5. [Menyimpan progres](#5-menyimpan-progres)
6. [Membaca dashboard](#6-membaca-dashboard)
7. [Tips belajar efektif di Antigravity](#7-tips-belajar-efektif-di-antigravity)
8. [Kalau ada masalah](#8-kalau-ada-masalah)
9. [Kamus istilah](#9-kamus-istilah)

---

## 1. Kenalan dulu: sistem ini apa?

Dapur Data adalah **sistem belajar mandiri** untuk menjadi **Advanced Data Analyst**, yaitu analis data yang bisa mengambil data dengan SQL, mengolahnya dengan Python, menilainya dengan statistik, menyajikannya lewat dashboard, dan memakai AI dengan cermat.

Ada tiga bagian yang bekerja sama:

| Bagian | Perannya | Ibaratnya |
|---|---|---|
| **Mentor AI** di Antigravity | Mengajar, membaca file latihan, menguji, dan menyimpan progres setelah disetujui | Head Chef yang membimbingmu |
| **Folder repo** di laptop | Tempat semua latihan, aturan (`AGENTS.md` & `.agents/`), dan catatan progres | Dapurmu |
| **GitHub** | Salinan online folder repo untuk backup, portofolio, dan pengaman GitHub Actions | Buku catatan dapur yang tersimpan aman di cloud |

### Temanya dapur 🍳

- Materi dibagi menjadi **8 fase** (0–7), seperti bagian-bagian dapur.
- Setiap materi adalah satu **resep**.
- Ujian disebut **dicicip**: mentor mencicipi hasil masakanmu.
- Setiap fase yang lulus menaikkan **pangkatmu**, dari **Trainee Dapur** sampai **Head Chef**.

### 8 fase yang akan kamu lalui

| Fase | Belajar apa | Proyek akhir fase |
|---|---|---|
| 🥚 0 | Python Dasar | Buku Resep Digital (program sederhana) |
| 🥕 1 | Pandas & Visualisasi | Laporan EDA (eksplorasi data) |
| 🔪 2 | SQL & Data Modeling | Studi Kasus SQL |
| 🍲 3 | Data Wrangling & Otomasi | Pipeline Data |
| ⚖️ 4 | Statistik untuk Analis | Analisis A/B Test |
| 🛒 5 | Business Analytics | Studi Kasus E-commerce |
| 🍽️ 6 | Excel, Power BI & Storytelling | Dashboard Power BI |
| ✨ 7 | AI untuk Analis | Capstone (proyek besar akhir) |

Setiap proyek akhir fase masuk ke folder `portfolio/` dan bisa kamu tunjukkan saat melamar kerja.

### Aturan paling penting

1. **Progres hanya naik lewat ujian yang lulus** (nilai minimal 80%), bukan karena "sudah pernah dibahas".
2. **Ujian boleh diulang tanpa batas.** Gagal itu bagian dari belajar, bukan hukuman.
3. **Satu resep pada satu waktu.** Resep berikutnya terbuka setelah resep yang sekarang lulus.

---

## 2. Persiapan laptop (sekali saja)

Perkiraan waktu: 30–45 menit. Siapkan internet yang stabil.

### Langkah 1: Buat akun GitHub

1. Buka https://github.com/signup lalu daftar.
2. Pilih **username** yang rapi, misalnya `tasya-data`. Username ini akan terlihat di portfoliomu, jadi hindari nama yang asal-asalan.
3. Buka email dan verifikasi akunmu.
4. **Catat username-mu**, nanti ditanyakan.

### Langkah 2: Buat repo kosong di GitHub

Repo adalah "folder online" di GitHub.

1. Login ke GitHub, klik tombol **+** di kanan atas → **New repository**.
2. Isi **Repository name** persis: `advanced-data-analyst-workflow`
3. Pilih **Public** (atau **Private** bila ingin privat). Di Antigravity, mentor membaca progres langsung dari folder lokal, sementara GitHub dipakai untuk backup, portofolio, dan pengaman GitHub Actions.
4. **Jangan centang apa pun** di bawahnya (*Add a README*, *.gitignore*, *license* dibiarkan kosong).
5. Klik **Create repository**. Halaman berikutnya boleh diabaikan.

### Langkah 3: Pasang tiga aplikasi

Pasang berurutan:

**a. Git** → https://git-scm.com/download/win
Unduh, buka, lalu klik **Next** terus sampai selesai. Pilihan bawaannya sudah tepat.

**b. Python** → https://www.python.org/downloads/
Klik tombol unduh versi terbaru. Saat penginstal terbuka:
> ⚠️ **Centang _Add python.exe to PATH_** di bagian bawah layar pertama. Ini langkah yang paling sering terlewat.

Lalu klik **Install Now**.

**c. VS Code** → https://code.visualstudio.com/
Saat memasang, centang **Add "Open with Code" action** supaya nanti bisa klik kanan folder lalu membukanya di VS Code.

Setelah VS Code terbuka, klik ikon **Extensions** (gambar kotak-kotak di sisi kiri), lalu cari dan pasang dua ekstensi ini (keduanya buatan Microsoft):
- **Python**
- **Jupyter**

**Cek pemasangan:** tekan tombol Windows, ketik `cmd`, buka **Command Prompt**, lalu ketik dua perintah ini satu per satu dan tekan Enter:

```text
python --version
git --version
```

Keduanya harus menampilkan nomor versi, misalnya `Python 3.13.1`. Kalau muncul tulisan *not recognized*, lihat bagian [8. Kalau ada masalah](#8-kalau-ada-masalah).

### Langkah 4: Taruh folder repo di laptop

Kamu akan menerima folder `advanced-data-analyst-workflow` (biasanya dalam bentuk zip). Ekstrak lalu taruh di:

```text
C:\Users\<nama-kamu>\Documents\advanced-data-analyst-workflow
```

> ⚠️ Jangan taruh di folder **OneDrive** atau Google Drive, karena sinkronisasi cloud bisa bentrok dengan Git.

### Langkah 5: Klik dua kali `Setup Awal.bat`

Buka folder repo, lalu klik dua kali **`Setup Awal.bat`**. Jendela hitam akan muncul dan bertanya beberapa hal:

| Pertanyaan | Jawab dengan |
|---|---|
| Username GitHub kamu | Username dari Langkah 1, misalnya `tasya-data` |
| Nama untuk riwayat Git | Namamu, misalnya `Tasya` |
| Email akun GitHub kamu | Email yang dipakai mendaftar GitHub |

Lalu akan muncul **jendela login GitHub**. Pilih **Sign in with your browser**, login, lalu klik **Authorize**.

Kalau muncul tulisan **✅ Setup selesai**, berhasil! 🎉 Cek dengan membuka `https://github.com/<username-mu>/advanced-data-analyst-workflow`; file-file repo seharusnya sudah ada di sana.

### Langkah 6 (opsional): Shortcut di Desktop

Jika sewaktu-waktu ingin menyimpan Evidence Entry secara manual lewat clipboard, klik kanan **`Simpan Progres.bat`** → **Show more options** → **Send to** → **Desktop (create shortcut)**.

---

## 3. Menyiapkan mentor di Antigravity (sekali saja)

Tidak perlu mengunggah file aturan atau menempelkan prompt panjang lagi! Semuanya sudah tertanam di dalam folder repo lewat **`AGENTS.md`**, hook `SessionStart` (`.agents/hooks.json`), dan 3 skill modular di **`.agents/skills/`** (`mentor-progres`, `mentor-materi`, `mentor-evaluasi`).

### Langkah 1: Buka folder repo sebagai Active Workspace

1. Buka aplikasi **Antigravity**.
2. Pilih **Open Folder / Workspace**, lalu arahkan ke:
   ```text
   C:\WORKSPACE\00_Learning_Room\learning system\advanced-data-analyst-workflow
   ```

### Langkah 2: Coba!

Buka percakapan baru di dalam workspace tersebut, lalu ketik:

```text
cek progres
```

Mentor otomatis membaca `state/dashboard.md` dan `state/state.yaml` lokal lalu menampilkan dashboard serta review yang jatuh tempo. Selengkapnya ada di [`docs/panduan_antigravity.md`](docs/panduan_antigravity.md).

---

## 4. Belajar sehari-hari

### Alur satu resep

```text
cek progres  →  lanjut (beberapa kali)  →  latihan  →  ujian  →  setujui YAML  →  resep berikutnya
```

1. **Buka percakapan baru** di workspace Antigravity Dapur Data, lalu ketik `cek progres`.
2. Ketik **`lanjut`** untuk mempelajari materi. Mentor menjelaskan 2–3 subtopik per sesi (atau 1–2 di Fase 0), lengkap dengan contoh kode.
3. **Coba sendiri kodenya** di notebook/editor (VS Code atau JupyterLab). Simpan di folder `latihan/` sesuai fasenya (lihat di bawah).
4. Ulangi `lanjut` sampai mentor bilang semua materi resep ini sudah tersaji.
5. Ketik **`latihan`** untuk pemanasan (tidak dinilai resmi). Kamu cukup menyebutkan nama file latihanmu agar mentor memeriksanya.
6. Kalau sudah siap, ketik **`ujian`**. Kerjakan di notebook/file di folder repo, lalu beri tahu mentor nama file-nya (atau tempel kode dan output-nya).
7. Kalau nilainya ≥ 80% dan dua keputusanmu sudah dijelaskan, mentor menampilkan **blok YAML**. Setelah kamu setujui, mentor langsung menyimpannya (bagian 5).
8. Mulai **percakapan baru** untuk resep berikutnya.

### Daftar command

Ketik salah satu kata ini di chat mentor:

| Ketik | Untuk |
|---|---|
| `cek progres` | Melihat dashboard dan review yang jatuh tempo |
| `lanjut` | Mempelajari materi resep aktif |
| `latihan` | Pemanasan: 3–5 soal + 1 challenge, tidak dinilai resmi |
| `ujian` | Ujian resmi resep aktif ("dicicip") |
| `review` | Mengulang resep lama yang sudah dijadwalkan untuk diulang |
| `simpan` | Merangkum sesi dan meminta blok YAML bila ada ujian yang selesai |
| `bingung` | Minta dijelaskan ulang dengan cara lain atau contoh lebih sederhana |
| `teruskan` | Melanjutkan jawaban mentor yang terpotong |

Kamu juga boleh bertanya bebas kapan saja, misalnya "kenapa error ini muncul?".

### Tempat menyimpan file latihan

| Fase | Simpan di |
|---|---|
| 0 | `latihan/0_python_dasar/` |
| 1 | `latihan/1_pandas_visualisasi/` |
| 2 | `latihan/2_sql/` |
| 3 | `latihan/3_wrangling_otomasi/` |
| 4 | `latihan/4_statistik/` |
| 5 | `latihan/5_business_analytics/` |
| 6 | `latihan/6_bi_storytelling/` |
| 7 | `latihan/7_ai_analytics/` |
| Proyek akhir fase | `portfolio/<nomor>_<nama-proyek>/` |

Beri nomor di depan nama file supaya urut, misalnya `01_setup.ipynb`, `02_variabel.ipynb`. Hindari spasi di nama file.

### Membuat notebook di VS Code

1. Klik kanan folder repo → **Open with Code**.
2. Di panel kiri, klik kanan folder `latihan/0_python_dasar` → **New File** → beri nama, misalnya `01_setup.ipynb`.
3. Klik **Select Kernel** di kanan atas → pilih **Python**.
4. Tulis kode di sel, lalu tekan **Shift+Enter** untuk menjalankannya.
5. Simpan dengan **Ctrl+S**.

### Review fleksibel

Setelah sebuah resep lulus, mentor akan menjadwalkan **review** sebagai prioritas `★` 7 hari kemudian (dan sekali lagi sekitar 30 hari kemudian). Namun kamu bebas me-review resep yang sudah selesai **kapan saja** tanpa wajib menunggu jeda 7 hari. Review berisi 2–3 soal singkat tanpa membuka catatan (prioritas pada `konsep_lemah`). Kalau lulus, statusnya naik menjadi 📖 **Resep Hafal**. Ketik `review` kapan pun ingin mengulang resep lama.

---

## 5. Menyimpan progres

Setiap kali lulus ujian atau review, mentor memberi blok seperti ini:

```yaml
id: 2026-11-05-py-dasar
modul: py_dasar
tanggal: 2026-11-05
jenis: validasi
skor_persen: 85
mode_ai: assisted
level_soal: "2 soal L1, 2 soal L2, challenge L2"
bukti:
  - latihan/0_python_dasar/02_variabel_operator.ipynb
pemahaman: >
  Keputusan 1: ... alasannya ...
  Keputusan 2: ... alasannya ...
keputusan: validated
```

Blok ini disebut **Evidence Entry**, yaitu bukti bahwa kamu lulus.

### Cara menyimpan (semi-otomatis dengan persetujuanmu)

1. Mentor menampilkan **seluruh** blok YAML Evidence Entry untuk kamu periksa.
2. Pastikan file di `bukti:` sudah kamu simpan (`Ctrl+S`) di folder repo dengan nama yang sama persis.
3. Balas dengan persetujuan (misalnya *"oke, simpan"*). Mentor otomatis menjalankan `tools/simpan.py` yang memeriksa rubrik, memperbarui `state.yaml` + `dashboard.md` + `state/evidence/`, lalu commit dan push ke GitHub.

*(Jalur manual tetap tersedia: kamu bisa menyalin blok YAML lalu klik dua kali **`Simpan Progres.bat`** kapan saja.)*

### Sebelum setuju simpan, pastikan

- ✅ File yang disebut di `bukti:` sudah **disimpan** (`Ctrl+S`) di folder repo.
- ✅ Nama dan lokasi filenya **sama persis** dengan yang tertulis di `bukti:`, termasuk huruf besar-kecil.
- ✅ Laptop terhubung internet (untuk push ke GitHub).

### Kalau muncul ❌ "Entri ditolak"

Tenang, tidak ada yang rusak. Mentor akan menunjukkan pesan error dari script dan memperbaikinya bersamamu sebelum diminta konfirmasi ulang.

---

## 6. Membaca dashboard

Saat kamu mengetik `cek progres`, mentor menampilkan dashboard. Contoh potongannya:

```text
🍳 DAPUR DATA: ADVANCED DATA ANALYST
👤 KOKI   : Tasya
🎖️ PANGKAT : Commis Chef
🎯 TARGET : Advanced Data Analyst

🥕 FASE 1 — PANDAS & VISUALISASI DASAR                   🔥 BERJALAN
│
├── 🥄 NumPy Esensial                               🍽️ TERSAJI
├── 🍳 PANDAS                                       🍳 MENU AKTIF
│   ├── 🥄 Series, DataFrame & Membaca Data         🍽️ TERSAJI
│   ├── 🥄 Seleksi & Filtering                      🍽️ TERSAJI
│   ├── 🥄 Data Cleaning Dasar                      🔥 SEDANG DIMASAK ◀
│   └── 🥄 GroupBy & Agregasi                       🔒 TERKUNCI
```

### Arti label

| Label | Artinya |
|---|---|
| 🔥 SEDANG DIMASAK | Resep yang sedang kamu pelajari |
| 🥄 SIAP DICICIP | Materi selesai, tinggal ujian |
| 🍽️ TERSAJI | Lulus ujian |
| 📖 RESEP HAFAL | Lulus review setelah jeda, tanda kamu benar-benar ingat |
| ⭐ SIGNATURE DISH | Sudah kamu pakai sendiri di dua kasus berbeda; tanda benar-benar menguasai |
| 🔒 TERKUNCI | Belum terbuka |
| ⏭️ OPSIONAL | Boleh dilewati |
| 🎁 | Proyek portfolio di akhir fase |

### Pangkat

| Fase yang sudah lulus | Pangkat |
|---|---|
| belum ada | Trainee Dapur |
| 0 | Commis Chef |
| 0–1 | Demi Chef de Partie |
| 0–2 | Chef de Partie |
| 0–3 | Senior Chef de Partie |
| 0–4 | Sous Chef |
| 0–5 | Executive Sous Chef |
| 0–6 | Chef de Cuisine |
| 0–7 | **Head Chef (Advanced Data Analyst)** 👑 |

---

## 7. Tips belajar efektif di Antigravity

Kebiasaan ini membuat belajarmu tetap terstruktur dan konsisten:

| Kebiasaan | Kenapa |
|---|---|
| **Cukup sebutkan path file di `latihan/`** saat minta koreksi | Mentor membaca langsung isi notebook/kode secara read-only |
| **Buka percakapan baru untuk setiap resep** | Menjaga konteks chat tetap bersih dan fokus pada satu resep |
| **Tulis sendiri kode latihan & ujianmu** | Mentor tidak akan menuliskan jawaban ke file-mu; pemahaman muncul saat kamu mencoba sendiri |
| **Gunakan `bingung`** kapan saja ada konsep yang terasa lompat | Mentor akan mengulang dengan analogi visual, tabel, atau contoh yang lebih kecil |
| Ketik **`teruskan`** bila materi dibagi per subtopik | Menjaga bacaan tetap ringkas dan tidak menumpuk dalam satu pesan |

---

## 8. Kalau ada masalah

| Masalah | Solusi |
|---|---|
| `python` atau `git` *not recognized* | Pasang ulang Python dan pastikan **Add python.exe to PATH** dicentang. Lalu tutup dan buka lagi Command Prompt |
| Setup Awal: *repository not found* | Cek nama repo di GitHub persis `advanced-data-analyst-workflow`, dan username yang kamu ketik benar |
| Setup Awal: *rejected* / *non-fast-forward* | Repo di GitHub tidak kosong. Hapus repo itu (Settings → paling bawah → Delete), buat ulang tanpa centang apa pun, lalu jalankan Setup Awal lagi |
| Jendela login GitHub tidak muncul | Jalankan lagi Setup Awal; pastikan browser default bisa membuka github.com |
| VS Code minta memasang *ipykernel* | Klik **Install** |
| Mentor tidak mengenali command Dapur Data | Pastikan folder repo ini sudah dibuka sebagai **Active Workspace** di Antigravity (`AGENTS.md` dan `.agents/` ada di sini) |
| Simpan Progres: *bukti tidak ditemukan* | Simpan file dulu (`Ctrl+S`), dan cocokkan nama/lokasinya dengan `bukti:` |
| Simpan Progres: push gagal | Progresmu sudah tersimpan di laptop. Cek internet lalu jalankan `git pull --rebase` dan `git push` |
| Mentor tidak mengikuti format atau lupa konteks | Buka percakapan baru di workspace ini, lalu ketik `cek progres` |

Kalau masih buntu, tempel pesan error lengkapnya ke chat mentor. Mentor bisa membantu membaca error.

---

## 9. Kamus istilah

| Istilah | Artinya |
|---|---|
| **Repo** (repository) | Folder proyek yang riwayat perubahannya dicatat Git |
| **Git** | Aplikasi pencatat riwayat perubahan file |
| **GitHub** | Situs tempat menyimpan repo secara online |
| **Commit** | Satu "foto" perubahan yang dicatat Git |
| **Push** | Mengirim commit dari laptop ke GitHub |
| **Notebook** (`.ipynb`) | File berisi sel kode dan sel penjelasan yang bisa dijalankan satu per satu |
| **Kernel** | Mesin Python yang menjalankan kode di notebook |
| **Evidence Entry** | Blok YAML berisi bukti kamu lulus ujian atau review |
| **YAML** | Format teks sederhana `kunci: nilai` yang dipakai Evidence Entry |
| **Resep** | Satu topik materi di sistem ini |
| **Dashboard** | Peta progresmu, dibuat otomatis dari catatan progres |
| **Mode AI** | Seberapa banyak AI membantumu saat ujian: `independent` (sendiri), `assisted` (dibantu petunjuk), `review` (AI hanya mengoreksi hasil akhir) |

---

Selamat memasak data, Chef Tasya! 🍳✨ Pelan-pelan saja; yang penting konsisten dan benar-benar paham.
