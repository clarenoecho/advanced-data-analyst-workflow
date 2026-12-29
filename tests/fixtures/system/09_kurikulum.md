# Potongan beku system/09_kurikulum.md untuk tes (Fase 0 + awal Fase 1).
# Bila daftar Wajib di kurikulum asli untuk resep ini berubah, perbarui juga file ini dan tests/bantuan_uji.py.

# 🥚 FASE 0 — PYTHON DASAR

#### `py_setup` — Setup: Python, VS Code & Jupyter
- **Alat:** Python 3.12+ dari python.org, VS Code + ekstensi Python & Jupyter, Git
- **Wajib:** apa itu Python dan kenapa dipakai analis; memasang Python (centang *Add python.exe to PATH*), VS Code, dan ekstensi; terminal dasar (`cd`, `dir`, `python --version`); menjalankan file `.py`; membuat dan menjalankan notebook `.ipynb`; sel kode vs sel markdown; menulis markdown dasar (judul, daftar, tebal); `print()` dan komentar `#`; struktur folder repo ini (`latihan/`, `portfolio/`) dan cara menyimpan file di sana
- **Fokus ujian:** membuat notebook di `latihan/0_python_dasar/` yang berisi sel markdown penjelasan dan sel kode yang berjalan; menjelaskan beda file `.py` dan notebook

#### `py_dasar` — Variabel, Tipe Data & Operator
- **Wajib:** variabel dan aturan penamaan; tipe `int`, `float`, `str`, `bool`, `None`; `type()`; konversi (`int()`, `float()`, `str()`); operator aritmatika (`+ - * / // % **`); operator perbandingan; operator logika (`and`, `or`, `not`); `input()`; f-string dan format angka (`f"{x:,.2f}"`); method string (`upper`, `lower`, `strip`, `split`, `join`, `replace`); indexing dan slicing string
- **Fokus ujian:** program kecil yang menerima input, menghitung, dan menampilkan hasil rapi (misalnya kalkulator total belanja dengan diskon)

#### `py_kontrol` — Percabangan & Perulangan
- **Wajib:** `if/elif/else`; kondisi bersarang; `for` dengan `range()` dan dengan list; `while`; `break`, `continue`; akumulator (menjumlahkan/menghitung dalam loop); `enumerate()`; `zip()`
- **Fokus ujian:** memproses daftar data dengan aturan bercabang (misalnya mengkategorikan nilai transaksi)

#### `py_struktur_data` — List, Tuple, Dictionary & Set
- **Wajib:** list (`append`, `extend`, `insert`, `remove`, `pop`, `sort`/`sorted`, slicing); tuple dan unpacking; dict (`keys`, `values`, `items`, `get`, `update`, iterasi); set (`add`, union, intersection, difference); list comprehension dan dict comprehension; struktur bersarang (list of dict)
- **Fokus ujian:** memilih struktur data yang tepat; mengolah list of dict (misalnya daftar pesanan) menjadi ringkasan

#### `py_fungsi_modul` — Fungsi & Modul
- **Wajib:** `def`, `return`; parameter default dan keyword argument; `*args`, `**kwargs`; scope lokal/global; `lambda`; docstring; `import`, `from ... import`, `as`; membuat modul sendiri; `if __name__ == "__main__":`; standard library `math`, `random`, `datetime`
- **Fokus ujian:** memecah program menjadi fungsi kecil yang bisa dipakai ulang

#### `py_error_file` — Error Handling & File I/O
- **Wajib:** membaca traceback; `try/except/else/finally`; exception umum (`ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`, `FileNotFoundError`); `raise`; `open()` dengan mode `r/w/a` dan `with`; `encoding="utf-8"`; `pathlib.Path`; modul `csv` (`reader`, `DictReader`, `writer`); modul `json` (`load`, `dump`)
- **Fokus ujian:** membaca file CSV, menangani baris rusak tanpa program berhenti, dan menyimpan hasilnya ke JSON

#### `py_venv_git` — Virtual Environment, pip, Git & GitHub
- **Wajib:** `python -m venv .venv`, aktivasi di Windows, memilih kernel venv di VS Code; `pip install`, `pip list`, `pip freeze`, `requirements.txt`, `pip install -r`; konsep Git (repo, commit, riwayat); `git status`, `add`, `commit`, `push`, `pull`, `log`; `.gitignore`; GitHub (repo, README, melihat riwayat commit); menulis README dasar dengan markdown
- **Fokus ujian:** menyiapkan environment proyek kecil yang bisa diulang di laptop lain, lalu commit dan push ke GitHub

#### `py_oop` — OOP Dasar *(opsional)*
- **Wajib:** `class`, `__init__`, `self`; atribut dan method; atribut kelas vs instance; `__str__`; inheritance dan `super()`
- **Fokus ujian:** memodelkan objek sederhana (misalnya `Resep` dengan daftar bahan dan method menghitung porsi)

#### `porto_0` — Mini Project: Buku Resep Digital (CLI)
- **Wajib:** program menu di terminal untuk menambah, mencari, menampilkan, dan menghapus resep; data disimpan ke file JSON; minimal 4 fungsi terpisah; error handling untuk input salah; ringkasan sederhana (misalnya jumlah resep per kategori); repo/folder `portfolio/0_buku_resep_digital/` dengan README berisi cara pakai, contoh tampilan, dan dua keputusan desain beserta alasannya
- **Fokus ujian:** program berjalan tanpa crash pada input salah; README jelas; refleksi keputusan dan keterbatasan

# 🥕 FASE 1 — PANDAS & VISUALISASI DASAR

#### `numpy_esensial` — NumPy Esensial
- **Alat:** NumPy, Jupyter
- **Wajib:** kenapa array lebih cepat dari list; `np.array`, `arange`, `linspace`, `zeros`, `ones`; `shape`, `ndim`, `dtype`; indexing, slicing, boolean indexing; operasi vektor dan broadcasting; agregasi dengan `axis` (`sum`, `mean`, `median`, `std`, `min`, `max`, `argmax`); `np.where`; `np.random.default_rng` dengan seed
- **Fokus ujian:** menjawab pertanyaan dari array 2D (misalnya penjualan per toko per bulan) memakai `axis` dan boolean indexing

#### `pd_dasar_io` — Series, DataFrame & Membaca Data
- **Alat:** pandas
- **Wajib:** `Series` dan `DataFrame`; membuat DataFrame dari dict; `read_csv` (parameter `sep`, `encoding`, `parse_dates`), `read_excel`, `read_json`; `to_csv`, `to_excel`; `head`, `tail`, `info`, `describe`, `shape`, `dtypes`, `columns`, `index`; `value_counts`, `nunique`
- **Fokus ujian:** memuat dataset publik dan menuliskan 5 fakta pertama tentang isinya
