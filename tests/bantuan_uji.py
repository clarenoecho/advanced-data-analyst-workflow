"""Bantuan bersama untuk tes: Evidence Entry contoh yang lengkap (cakupan + rekaman ujian).

Cakupan mengikuti tests/fixtures/system/09_kurikulum.md, dan skor tiap soal disamakan dengan
skor_persen supaya hitungan ulang di progress.py cocok.
"""

CAKUPAN = {
    "py_setup": [
        "apa itu python dan kenapa dipakai analis",
        "memasang python (centang *Add python.exe to PATH*), vs code, dan ekstensi",
        "terminal dasar (`cd`, `dir`, `python --version`)",
        "menjalankan file `.py`",
        "membuat dan menjalankan notebook `.ipynb`",
        "sel kode vs sel markdown",
        "menulis markdown dasar (judul, daftar, tebal)",
        "`print()` dan komentar `#`",
        "struktur folder repo ini (`latihan/`, `portfolio/`) dan cara menyimpan file di sana",
    ],
    "py_dasar": [
        "variabel dan aturan penamaan",
        "tipe `int`, `float`, `str`, `bool`, `None`",
        "`type()`",
        "konversi (`int()`, `float()`, `str()`)",
        "operator aritmatika (`+ - * / // % **`)",
        "operator perbandingan",
        "operator logika (`and`, `or`, `not`)",
        "`input()`",
        'f-string dan format angka (`f"{x:,.2f}"`)',
        "method string (`upper`, `lower`, `strip`, `split`, `join`, `replace`)",
        "indexing dan slicing string",
    ],
    "py_kontrol": [
        "`if/elif/else`",
        "kondisi bersarang",
        "`for` dengan `range()` dan dengan list",
        "`while`",
        "`break`, `continue`",
        "akumulator (menjumlahkan/menghitung dalam loop)",
        "`enumerate()`",
        "`zip()`",
    ],
    "py_struktur_data": [
        "list (`append`, `extend`, `insert`, `remove`, `pop`, `sort`/`sorted`, slicing)",
        "tuple dan unpacking",
        "dict (`keys`, `values`, `items`, `get`, `update`, iterasi)",
        "set (`add`, union, intersection, difference)",
        "list comprehension dan dict comprehension",
        "struktur bersarang (list of dict)",
    ],
    "py_fungsi_modul": [
        "`def`, `return`",
        "parameter default dan keyword argument",
        "`*args`, `**kwargs`",
        "scope lokal/global",
        "`lambda`",
        "docstring",
        "`import`, `from ... import`, `as`",
        "membuat modul sendiri",
        '`if __name__ == "__main__":`',
        "standard library `math`, `random`, `datetime`",
    ],
    "py_error_file": [
        "membaca traceback",
        "`try/except/else/finally`",
        "exception umum (`ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`, `FileNotFoundError`)",
        "`raise`",
        "`open()` dengan mode `r/w/a` dan `with`",
        '`encoding="utf-8"`',
        "`pathlib.Path`",
        "modul `csv` (`reader`, `DictReader`, `writer`)",
        "modul `json` (`load`, `dump`)",
    ],
    "py_venv_git": [
        "`python -m venv .venv`, aktivasi di Windows, memilih kernel venv di VS Code",
        "`pip install`, `pip list`, `pip freeze`, `requirements.txt`, `pip install -r`",
        "konsep Git (repo, commit, riwayat)",
        "`git status`, `add`, `commit`, `push`, `pull`, `log`",
        "`.gitignore`",
        "GitHub (repo, README, melihat riwayat commit)",
        "menulis README dasar dengan markdown",
    ],
    "py_oop": [
        "`class`, `__init__`, `self`",
        "atribut dan method",
        "atribut kelas vs instance",
        "`__str__`",
        "inheritance dan `super()`",
    ],
    "numpy_esensial": [
        "kenapa array lebih cepat dari list",
        "`np.array`, `arange`, `linspace`, `zeros`, `ones`",
        "`shape`, `ndim`, `dtype`",
        "indexing, slicing, boolean indexing",
        "operasi vektor dan broadcasting",
        "agregasi dengan `axis` (`sum`, `mean`, `median`, `std`, `min`, `max`, `argmax`)",
        "`np.where`",
        "`np.random.default_rng` dengan seed",
    ],
    "pd_dasar_io": [
        "`Series` dan `DataFrame`",
        "membuat DataFrame dari dict",
        "`read_csv` (parameter `sep`, `encoding`, `parse_dates`), `read_excel`, `read_json`",
        "`to_csv`, `to_excel`",
        "`head`, `tail`, `info`, `describe`, `shape`, `dtypes`, `columns`, `index`",
        "`value_counts`, `nunique`",
    ],
}


def rekaman_ujian(jenis, modul, skor):
    if not isinstance(skor, (int, float)) or isinstance(skor, bool):
        return None
    if jenis == "validasi" and modul in CAKUPAN:
        return {
            "soal": [
                {"level": "L1", "pertanyaan": "Soal 1", "skor": skor},
                {"level": "L2", "pertanyaan": "Soal 2", "skor": skor},
                {"level": "L1", "pertanyaan": "Soal 3", "skor": skor},
            ],
            "challenge": {
                "level": "L2",
                "deskripsi": "Challenge dataset baru",
                "skor": skor,
            },
        }
    if jenis == "retrieval":
        return {
            "soal": [
                {"level": "L2", "pertanyaan": "Retrieval 1", "skor": skor},
                {"level": "L1", "pertanyaan": "Retrieval 2", "skor": skor},
            ]
        }
    return None


def lengkapi(e: dict, kw: dict) -> dict:
    """Isi cakupan dan ujian otomatis kecuali tes menentukannya sendiri."""
    if "cakupan" not in kw and e.get("modul") in CAKUPAN:
        e["cakupan"] = CAKUPAN[e["modul"]]
    if "ujian" not in kw:
        u = rekaman_ujian(e.get("jenis"), e.get("modul"), e.get("skor_persen"))
        if u is not None:
            e["ujian"] = u
    return {k: v for k, v in e.items() if v is not None or k in kw}
