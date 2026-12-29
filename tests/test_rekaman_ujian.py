"""Tes untuk aturan rekaman ujian di tools/progress.py: cakupan, soal/challenge, konsep lemah, statistik.
Jalankan dari akar repo:
    python -m unittest discover -s tests -v
"""
import contextlib
import io
import unittest

from test_progress import Base, P, D  # Base tidak punya tes sendiri, jadi tidak dijalankan dua kali


def soal(*skor_level):
    return [{"level": lv, "pertanyaan": f"Soal {i}", "skor": s} for i, (s, lv) in enumerate(skor_level, 1)]


class TestParseKurikulum(unittest.TestCase):
    TEKS = (
        "# Fase\n\n"
        "#### `a` — A\n"
        "- **Wajib:** `try/except/else/finally`; exception umum (`ValueError`, `KeyError`); `encoding=\"utf-8\"`; modul `csv` (`reader`, `DictReader`)\n"
        "- **Fokus ujian:** x, y\n"
        "#### `b` — B\n"
        "- **Wajib:**\n"
        "  - Membuat array: `np.array`, `arange`\n"
        "  - Broadcasting, vectorization\n"
        "- **Fokus retrieval:** z\n"
        "#### `c` — C\n"
        "- **Wajib:** `histplot` (`bins`, `hue`), `set_xlim`/`set_ylim`, format (`png`, `pdf`)\n"
        "## Bagian lain\n"
        "- **Wajib:** bukan milik resep mana pun\n"
    )

    def test_titik_koma_dan_kurung_terjaga(self):
        k = P.parse_kurikulum(self.TEKS)
        self.assertEqual(k["a"]["kunci"], ["try/except/else/finally", "exception umum", 'encoding="utf-8"', "modul csv"])

    def test_daftar_bertingkat_satu_butir_satu_item(self):
        k = P.parse_kurikulum(self.TEKS)
        self.assertEqual(k["b"]["kunci"], ["membuat array", "broadcasting, vectorization"])
        self.assertEqual(set(k), {"a", "b", "c"})

    def test_fallback_pemisah_koma(self):
        k = P.parse_kurikulum(self.TEKS)
        self.assertEqual(k["c"]["kunci"], ["histplot", "set_xlim/set_ylim", "format"])

    def test_norm_item_menerima_salinan_mentah(self):
        self.assertEqual(P.norm_item("modul `csv` (`reader`, `DictReader`, `writer`)"), "modul csv")
        self.assertEqual(P.norm_item("  Modul CSV  "), "modul csv")


class TestCakupan(Base):
    def test_validasi_tanpa_cakupan_ditolak(self):
        with self.assertRaisesRegex(P.StateError, "cakupan wajib diisi"):
            self.apply(cakupan=[])

    def test_materi_harus_mencakup_semua_wajib(self):
        self.apply()  # py_setup lulus, py_dasar menjadi resep aktif
        with self.assertRaises(P.StateError) as cm:
            self.apply(id="dasar-1", modul="py_dasar", cakupan=["variabel dan aturan penamaan", "`type()`"])
        self.assertIn("Yang belum:", str(cm.exception))
        self.assertIn("indexing dan slicing string", str(cm.exception))
        self.assertEqual(self.item("py_dasar")["status"], "aktif")

    def test_item_asing_hanya_peringatan(self):
        from bantuan_uji import CAKUPAN
        msgs, _ = self.apply(cakupan=list(CAKUPAN["py_setup"]) + ["item asing buatan"])
        self.assertTrue(any("tidak dikenal" in m and "item asing buatan" in m for m in msgs))
        self.assertEqual(self.item("py_setup")["status"], "validated")

    def test_retrieval_cukup_sebagian_wajib(self):
        self.apply()
        self.apply(modul="py_setup", id="setup-r", jenis="retrieval", mode_ai="independent",
                   keputusan="retained", cakupan=["terminal dasar (`cd`, `dir`)"])
        self.assertEqual(self.item("py_setup")["status"], "retained")

    def test_retrieval_tanpa_item_wajib_ditolak(self):
        self.apply()
        with self.assertRaisesRegex(P.StateError, "minimal satu item Wajib"):
            self.apply(modul="py_setup", id="setup-r", jenis="retrieval", mode_ai="independent",
                       keputusan="retained", cakupan=["pandas groupby"])

    def test_resep_tanpa_kurikulum_ditolak(self):
        (self.tmp / "system" / "09_kurikulum.md").write_text("# kosong\n", encoding="utf-8")
        with self.assertRaisesRegex(P.StateError, "belum punya daftar Wajib"):
            self.apply()


class TestUjian(Base):
    def ujian(self, s, ch=None):
        u = {"soal": s}
        if ch is not None:
            u["challenge"] = ch
        return u

    def test_ujian_wajib_ada(self):
        with self.assertRaisesRegex(P.StateError, "kolom ujian wajib diisi"):
            self.apply(ujian=None)

    def test_skor_dihitung_ulang(self):
        u = self.ujian(soal((100, "L1"), (80, "L2"), (60, "L1")), {"level": "L2", "deskripsi": "c", "skor": 90})
        self.apply(ujian=u, skor_persen=85)  # 0.5*80 + 0.5*90
        self.assertEqual(self.item("py_setup")["status"], "validated")

    def test_skor_tidak_cocok_ditolak(self):
        u = self.ujian(soal((100, "L1"), (80, "L2"), (60, "L1")), {"level": "L2", "deskripsi": "c", "skor": 50})
        with self.assertRaisesRegex(P.StateError, "tidak sama dengan hitungan"):
            self.apply(ujian=u, skor_persen=90)  # hitungan sebenarnya 65

    def test_minimal_satu_soal_l2(self):
        u = self.ujian(soal((90, "L1"), (90, "L1"), (90, "L1")), {"level": "L1", "deskripsi": "c", "skor": 90})
        with self.assertRaisesRegex(P.StateError, "minimal satu soal level L2"):
            self.apply(ujian=u)

    def test_challenge_wajib_untuk_validasi(self):
        with self.assertRaisesRegex(P.StateError, "challenge wajib diisi"):
            self.apply(ujian=self.ujian(soal((90, "L2"), (90, "L1"), (90, "L1"))))

    def test_retrieval_tanpa_challenge(self):
        self.apply()
        u = self.ujian(soal((90, "L2"), (90, "L1")), {"level": "L2", "deskripsi": "c", "skor": 90})
        with self.assertRaisesRegex(P.StateError, "tanpa challenge"):
            self.apply(modul="py_setup", jenis="retrieval", mode_ai="independent", keputusan="retained", ujian=u)

    def test_soal_tanpa_pertanyaan_ditolak(self):
        u = self.ujian([{"level": "L2", "skor": 90}] + soal((90, "L1"), (90, "L1")),
                       {"level": "L2", "deskripsi": "c", "skor": 90})
        with self.assertRaisesRegex(P.StateError, "pertanyaan wajib diisi"):
            self.apply(ujian=u)

    def test_tersimpan_di_evidence(self):
        self.apply()
        isi = (self.tmp / "state" / "evidence" / "uji-1.yaml").read_text(encoding="utf-8")
        self.assertIn("pertanyaan: Soal 1", isi)
        self.assertIn("cakupan:", isi)


class TestKonsepLemah(Base):
    def test_kesalahan_dicatat_walau_gagal(self):
        self.apply(skor_persen=60, keputusan="tetap", kesalahan=["terminal dasar: lupa perintah cd"])
        it = self.item("py_setup")
        self.assertEqual(it["status"], "aktif")
        self.assertEqual(it["konsep_lemah"], ["terminal dasar: lupa perintah cd"])
        errors, _ = P.check(self.repo)
        self.assertEqual(errors, [])

    def test_kesalahan_konsep_sama_ditimpa_dan_teratasi_dihapus(self):
        self.apply(skor_persen=60, keputusan="tetap", kesalahan=["terminal dasar: lama", "print: baru"])
        self.apply(id="uji-2", skor_persen=60, keputusan="tetap", kesalahan=["Terminal Dasar: baru"])
        self.assertEqual(self.item("py_setup")["konsep_lemah"], ["print: baru", "Terminal Dasar: baru"])
        self.apply(id="uji-3", teratasi=["terminal dasar", "print"])
        self.assertNotIn("konsep_lemah", self.item("py_setup"))

    def test_konsep_lemah_bukan_daftar_ditolak_check(self):
        data, _ = self.repo.load()
        P.find(data, "py_setup")[1]["item"]["konsep_lemah"] = "terminal"
        errors, _ = P.check(self.repo, data)
        self.assertTrue(any("konsep_lemah" in e for e in errors))


class TestStatistikDanCli(Base):
    def jalan(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            kode = P.main(["--root", str(self.tmp), "--today", "2026-11-01", *args])
        return kode, out.getvalue()

    def test_statistik(self):
        self.apply(skor_persen=70, keputusan="tetap", kesalahan=["terminal dasar: lupa cd"])
        self.apply(id="uji-2")
        kode, out = self.jalan("statistik")
        self.assertEqual(kode, 0)
        self.assertIn("Tren skor", out)
        self.assertIn("2 percobaan (skor: 70, 90)", out)
        self.assertIn("Setup: Python, VS Code & Jupyter: terminal dasar: lupa cd", out)

    def test_statistik_tanpa_evidence_berskor(self):
        kode, out = self.jalan("statistik")
        self.assertEqual(kode, 0)
        self.assertIn("(belum ada)", out)

    def test_cli_cakupan(self):
        kode, out = self.jalan("cakupan", "py_error_file")
        self.assertEqual(kode, 0)
        self.assertIn('- "membaca traceback"', out)
        self.assertIn('- "modul csv"', out)


if __name__ == "__main__":
    unittest.main()
