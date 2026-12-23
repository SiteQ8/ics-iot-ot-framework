"""The two tools against ports that are open or shut on paper. No test opens a connection."""

import contextlib
import csv
import importlib.util
import io
import json
import pathlib
import re
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]


def tool(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker = tool(ROOT / "tools/compliance-checker/checker.py")
inventory = tool(ROOT / "tools/asset-inventory/inventory.py")


def quiet(call, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        call(*args)
    return out.getvalue()


class Checker(unittest.TestCase):
    def results(self, *open_ports):
        with mock.patch.object(checker, "answers", lambda host, port, timeout: port in open_ports):
            return {r["text"]: r for r in checker.check("203.0.113.45")}

    def test_an_open_telnet_port_is_a_no(self):
        found = self.results(23)
        self.assertEqual(found["Telnet is off"]["result"], "no")
        self.assertEqual(found["Telnet is off"]["note"], "Port 23 answers")
        self.assertEqual(found["FTP is off"]["result"], "yes")

    def test_what_nobody_can_see_from_the_network_is_not_answered(self):
        self.assertEqual(sum(r["result"] == "by hand" for r in self.results().values()), len(checker.BY_HAND))

    def test_a_narrow_terminal_gets_lines_that_end_at_a_word(self):
        with mock.patch.object(checker, "answers", lambda host, port, timeout: port in (21, 23, 513, 514)):
            results = checker.check("203.0.113.45")
        whole, narrow = quiet(checker.show, results), quiet(checker.show, results, 50)
        self.assertLessEqual(max(map(len, narrow.splitlines())), 50)
        self.assertEqual(whole.split(), narrow.split())
        self.assertIn("  no       DEV-06  Telnet is off\n                   Port 23 answers\n", narrow)
        self.assertEqual(len(whole.splitlines()), 2 + sum(1 + bool(r["note"]) for r in results))

    def test_every_line_is_in_the_checklist(self):
        checklist = (ROOT / "checklists/ics-baseline.md").read_text(encoding="utf-8")
        for line, *_ in checker.CHECKS + checker.BY_HAND:
            self.assertIn(f"| {line} |", checklist)


class Inventory(unittest.TestCase):
    PLATE = bytes(7) + bytes([0x2B, 0x0E, 1, 1, 0, 0, 2, 0, 5]) + b"=Acme" + bytes([1, 3]) + b"P\x1b1"

    def test_the_nameplate(self):
        self.assertEqual(inventory.read_nameplate(self.PLATE), {"maker": "=Acme", "product": "P1"})
        self.assertEqual(inventory.read_nameplate(b""), {})
        self.assertEqual(inventory.read_nameplate(bytes(7) + b"\xab\x01"), {})

    def test_a_network_larger_than_256_is_refused(self):
        self.assertEqual(len(inventory.addresses("203.0.113.0/24")), 254)
        self.assertEqual(inventory.addresses("203.0.113.45"), ["203.0.113.45"])
        with self.assertRaises(ValueError):
            inventory.addresses("10.0.0.0/16")

    def test_the_list_is_saved(self):
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(inventory, "answers", lambda address, port, timeout: address.endswith(".2") and port == 502), \
                mock.patch.object(inventory, "ask_modbus", lambda address, timeout: inventory.read_nameplate(self.PLATE)):
            for kind in ("json", "csv"):
                path = pathlib.Path(folder, "list." + kind)
                shown = quiet(inventory.main, ["--network", "203.0.113.0/30", "--pause", "0", "-o", str(path)])
                self.assertIn("203.0.113.2", shown)
                self.assertNotIn("203.0.113.1 ", shown)
                if kind == "json":
                    device, = json.loads(path.read_text(encoding="utf-8"))["devices"]
                    self.assertEqual(device["asks_who_is_calling"], {"Modbus": "never"})
                else:
                    rows = list(csv.DictReader(path.read_text(encoding="utf-8").splitlines()))
                    self.assertEqual(rows[0]["maker"], "'=Acme")


class Documents(unittest.TestCase):
    def test_every_link_leads_somewhere(self):
        for page in ROOT.rglob("*.md"):
            text = page.read_text(encoding="utf-8")
            for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)\s]+)\)", text):
                path, _, anchor = target.partition("#")
                goal = (page.parent / path).resolve()
                self.assertTrue(goal.exists(), f"{page.name}: {target}")
                if anchor:
                    heads = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                             for h in re.findall(r"^#+ (.+)$", goal.read_text(encoding="utf-8"), re.M)]
                    self.assertIn(anchor, heads, f"{page.name}: {target}")

    def test_the_checklist_counts_its_own_lines(self):
        text = (ROOT / "checklists/ics-baseline.md").read_text(encoding="utf-8")
        lines = re.findall(r"^\| ([A-Z]{3}-\d\d) \|", text, re.M)
        self.assertEqual(len(lines), len(set(lines)))
        self.assertIn(f"| All | {len(lines)} |", text)
        self.assertTrue(text.split("\n")[2].startswith(f"{len(lines)} lines"))


if __name__ == "__main__":
    unittest.main()
