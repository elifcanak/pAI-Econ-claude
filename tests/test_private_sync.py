import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
import json

p = Path(__file__).resolve().parents[1] / "scripts" / "private_sync.py"
spec = importlib.util.spec_from_file_location("private_sync", p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class SafetyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.calls = []
        self.url = "https://github.com/owner/paper.git"
        self.info = {"full_name":"owner/paper", "private":True, "visibility":"private",
                     "permissions":{"push":True}, "default_branch":"main"}
        self.state = {"head":"abc", "remote":"abc", "staged":""}

    def tearDown(self):
        self.tmp.cleanup()

    def fakegit(self, root, *args, **kwargs):
        self.calls.append(args)
        if args == ("rev-parse","--show-toplevel"):
            out = str(self.root)
        elif args == ("remote",):
            out = "origin"
        elif args[:2] == ("remote","get-url"):
            out = self.url
        elif args == ("symbolic-ref","--short","HEAD"):
            out = "main"
        elif args[:2] == ("ls-remote","--heads"):
            out = self.state["remote"] + "\trefs/heads/main"
        elif args == ("rev-parse","--verify","HEAD"):
            out = self.state["head"]
        elif args == ("diff","--cached","--name-only"):
            out = self.state["staged"]
        elif args == ("diff","--cached","--name-only","-z"):
            out = "state.json\0handoff.md\0"
        elif args[:2] == ("--literal-pathspecs","add"):
            out = ""
        elif args[0] == "commit":
            self.state["head"] = "def"
            out = ""
        elif args[0] == "push":
            self.state["remote"] = "def"
            out = ""
        else:
            raise AssertionError(args)
        return SimpleNamespace(stdout=out,returncode=0)

    def fakegh(self,*args,**kwargs):
        return SimpleNamespace(stdout=json.dumps(self.info),returncode=0)

    def verify_with(self):
        with patch.object(m,"git",self.fakegit),patch.object(m,"run",self.fakegh):
            return m.verify(self.root,"owner/paper")

    def test_verified(self):
        self.assertEqual(self.verify_with()[1],"main")

    def test_public_rejected(self):
        self.info.update(private=False,visibility="public")
        with self.assertRaises(m.SafetyError): self.verify_with()

    def test_wrong_remote_rejected(self):
        self.url = "https://github.com/other/public.git"
        with self.assertRaises(m.SafetyError): self.verify_with()

    def test_unsafe_paths(self):
        for path in ["../other.md",".env","keys.pem","./state.json","C:/secret.md","credentials.json"]:
            with self.subTest(path=path),self.assertRaises(m.SafetyError):
                m.validate_path(self.root,path)
        self.assertEqual(m.validate_path(self.root,"outputs/model.md"),"outputs/model.md")

    def test_sync_and_divergence(self):
        for name in ["state.json","handoff.md"]:
            (self.root/name).write_text("test")
        with patch.object(m,"git",self.fakegit),patch.object(m,"run",self.fakegh):
            self.state["remote"]="different"
            with self.assertRaises(m.SafetyError):
                m.sync(self.root,"owner/paper","test",["state.json","handoff.md"])
            self.assertFalse(any(c[0]=="push" for c in self.calls))
            self.state["remote"]="abc"
            m.sync(self.root,"owner/paper","test",["state.json","handoff.md"])
            self.assertEqual(self.state["remote"],"def")

if __name__=="__main__":
    unittest.main()
