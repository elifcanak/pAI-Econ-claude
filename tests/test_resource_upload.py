import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

p = Path(__file__).resolve().parents[1] / "scripts" / "resource_upload.py"
spec = importlib.util.spec_from_file_location("resource_upload", p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class CompareTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "01 A.pdf").write_bytes(b"one")
        (self.dir / "02 Bé.html").write_bytes(b"four")

    def tearDown(self):
        self.tmp.cleanup()

    def test_everything_new(self):
        r = m.compare(self.dir, [])
        self.assertEqual([x["title"] for x in r["upload"]], ["01 A.pdf", "02 Bé.html"])
        first = r["upload"][0]
        self.assertEqual(first["type"], "application/pdf")
        self.assertTrue(first["reference"].startswith(
            "sha256:" + hashlib.sha256(b"one").hexdigest() + ":"))
        self.assertNotIn("\\", first["reference"])

    def test_second_run_uploads_only_new_files(self):
        r = m.compare(self.dir, [{"title": "01 A.pdf", "fileSize": "3"}])
        self.assertEqual([x["title"] for x in r["upload"]], ["02 Bé.html"])
        self.assertEqual(r["stored"], ["01 A.pdf"])

    def test_different_size_is_conflict_not_overwrite(self):
        r = m.compare(self.dir, [{"title": "01 A.pdf", "fileSize": "9"}])
        self.assertEqual(r["conflict"], ["01 A.pdf"])
        self.assertNotIn("01 A.pdf", [x["title"] for x in r["upload"]])

    def test_duplicate_in_cloud_is_conflict(self):
        twice = [{"title": "01 A.pdf", "fileSize": "3"}] * 2
        self.assertEqual(m.compare(self.dir, twice)["conflict"], ["01 A.pdf"])

    def test_refuses_other_types_and_empty_files(self):
        (self.dir / ".env").write_text("x")
        (self.dir / "run.exe").write_bytes(b"x")
        (self.dir / "03 empty.pdf").write_bytes(b"")
        r = m.compare(self.dir, [])
        self.assertEqual({n for n, _ in r["refused"]}, {".env", "run.exe", "03 empty.pdf"})

    def test_too_large_until_the_researcher_uploads_it(self):
        r = m.compare(self.dir, [], limit_mb=0.0000035)
        self.assertEqual(r["too_large"], ["02 Bé.html"])
        self.assertEqual([x["title"] for x in r["upload"]], ["01 A.pdf"])
        stored = [{"title": "02 Bé.html", "fileSize": "4"}]
        self.assertEqual(m.compare(self.dir, stored, 0.0000035)["too_large"], [])

    def test_copy_adds_missing_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as t:
            target = Path(t)
            (target / "01 A.pdf").write_bytes(b"two")  # same size, other content
            r = m.copy(self.dir, target)
            self.assertEqual((r["copied"], r["conflict"]), (["02 Bé.html"], ["01 A.pdf"]))
            self.assertEqual((target / "01 A.pdf").read_bytes(), b"two")
            self.assertEqual((target / "02 Bé.html").read_bytes(), b"four")
            self.assertEqual(m.copy(self.dir, target)["stored"], ["02 Bé.html"])

    def test_copy_needs_an_existing_separate_folder(self):
        with self.assertRaises(OSError):
            m.copy(self.dir, self.dir / "absent")
        with self.assertRaises(ValueError):
            m.copy(self.dir, self.dir)

    def test_reports_files_only_in_cloud(self):
        r = m.compare(self.dir, [{"title": "extra.pdf", "fileSize": "1"}])
        self.assertEqual(r["only_in_cloud"], ["extra.pdf"])


if __name__ == "__main__":
    unittest.main()
