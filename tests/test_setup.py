"""Tes untuk tools/setup_awal.py dan tools/atur_github.py.
Memakai salinan repo di folder sementara dan remote bare sungguhan (tanpa jaringan).
"""
import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def muat(nama):
    spec = importlib.util.spec_from_file_location(nama, ROOT / "tools" / f"{nama}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SA = muat("setup_awal")
AG = muat("atur_github")
P = muat("progress")


def git(cwd, *args):
    r = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise AssertionError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


def salin_repo(tujuan: Path):
    shutil.copytree(ROOT, tujuan, ignore=shutil.ignore_patterns(".git", "__pycache__", "paket_project"))


class TestAturGithub(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.work = self.tmp / "work"
        salin_repo(self.work)
        # File uji sintetis karena repo aktif sudah mengisi username asli
        (self.work / "docs" / "contoh_uji.md").write_text(
            f"https://raw.githubusercontent.com/{AG.PENANDA}/advanced-data-analyst-workflow/main/state/dashboard.md\n",
            encoding="utf-8",
        )
        arsip = self.work / "docs" / "arsip_chatgpt"
        arsip.mkdir(parents=True, exist_ok=True)
        (arsip / "lama.md").write_text(f"arsip {AG.PENANDA}\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def jalan(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            return AG.main(["--root", str(self.work), *args])

    def test_arsip_chatgpt_dikecualikan(self):
        sasaran = {p.relative_to(self.work).as_posix() for p in AG.sasaran(self.work)}
        self.assertIn("docs/contoh_uji.md", sasaran)
        self.assertNotIn("docs/arsip_chatgpt/lama.md", sasaran)

    def test_mengganti_semua_penanda(self):
        self.assertEqual(self.jalan("tasya-data"), 0)
        for p in AG.sasaran(self.work):
            self.assertNotIn(AG.PENANDA, p.read_text(encoding="utf-8"), p)
        teks = (self.work / "docs" / "contoh_uji.md").read_text(encoding="utf-8")
        self.assertIn("raw.githubusercontent.com/tasya-data/advanced-data-analyst-workflow/main/state/dashboard.md", teks)
        # file arsip tidak disentuh
        self.assertIn(AG.PENANDA, (self.work / "docs" / "arsip_chatgpt" / "lama.md").read_text(encoding="utf-8"))

    def test_dry_tidak_mengubah(self):
        sebelum = (self.work / "docs" / "contoh_uji.md").read_text(encoding="utf-8")
        self.assertEqual(self.jalan("tasya-data", "--dry"), 0)
        self.assertEqual(sebelum, (self.work / "docs" / "contoh_uji.md").read_text(encoding="utf-8"))

    def test_username_tidak_sah_ditolak(self):
        for bad in ("-tasya", "tasya data", "tasya/x", "a" * 40, "tasya--data"):
            self.assertEqual(self.jalan("--", bad), 1, bad)


class TestSetupAwal(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.work = self.tmp / "work"
        self.remote = self.tmp / "remote.git"
        salin_repo(self.work)
        (self.work / "docs" / "contoh_uji.md").write_text(f"repo/{AG.PENANDA}/x\n", encoding="utf-8")
        git(self.tmp, "init", "--bare", "-b", "main", str(self.remote))
        # konfigurasi git global palsu supaya tes tidak menyentuh milik pengguna
        self.env_lama = {k: os.environ.get(k) for k in ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM")}
        os.environ["GIT_CONFIG_GLOBAL"] = str(self.tmp / "gitconfig")
        os.environ["GIT_CONFIG_NOSYSTEM"] = "1"
        (self.tmp / "gitconfig").write_text("[commit]\n\tgpgsign = false\n", encoding="utf-8")
        # origin diarahkan ke remote bare (setup tidak menimpa origin yang sudah ada)
        git(self.work, "init", "-b", "main")
        git(self.work, "remote", "add", "origin", str(self.remote))

    def tearDown(self):
        for k, v in self.env_lama.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def jalan(self, username="tasya-data", jawaban=("Tasya", "tasya@example.com")):
        it = iter(jawaban)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            kode = SA.proses(self.work, username, pasang=False, push=True, tanya_fn=lambda _: next(it))
        return kode, out.getvalue()

    def test_setup_lengkap(self):
        kode, keluar = self.jalan()
        self.assertEqual(kode, 0, keluar)
        self.assertEqual(git(self.remote, "log", "-1", "--format=%s", "main"), "awal: Dapur Data siap dipakai")
        self.assertEqual(git(self.work, "config", "user.name"), "Tasya")
        teks = (self.work / "docs" / "contoh_uji.md").read_text(encoding="utf-8")
        self.assertIn("repo/tasya-data/x", teks)
        self.assertFalse((self.work / "paket_project").exists())
        berkas = git(self.remote, "ls-tree", "-r", "--name-only", "main").splitlines()
        self.assertIn("AGENTS.md", berkas)
        self.assertIn(".agents/hooks.json", berkas)
        self.assertIn(".agents/hooks/session_start.py", berkas)
        self.assertIn(".agents/skills/mentor-progres/SKILL.md", berkas)
        self.assertIn(".agents/skills/mentor-materi/SKILL.md", berkas)
        self.assertIn(".agents/skills/mentor-evaluasi/SKILL.md", berkas)
        self.assertIn("state/state.yaml", berkas)
        self.assertIn("latihan/0_python_dasar/.gitkeep", berkas)
        self.assertFalse(any("__pycache__" in b for b in berkas))
        self.assertEqual(P.check(P.Repo(self.work))[0], [])

    def test_aman_dijalankan_ulang(self):
        self.jalan()
        kode, keluar = self.jalan(jawaban=())
        self.assertEqual(kode, 0, keluar)
        self.assertIn("sudah terisi", keluar)
        self.assertEqual(git(self.remote, "rev-list", "--count", "main"), "1")

    def test_username_tidak_sah(self):
        with self.assertRaises(SA.Gagal):
            self.jalan(username="bukan username")


if __name__ == "__main__":
    unittest.main()
