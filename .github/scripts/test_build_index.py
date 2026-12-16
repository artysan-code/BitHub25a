"""Test di build-index. Esecuzione:
  python3 -m unittest discover -s .github/scripts -p 'test_*.py'
"""
import importlib.util
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("build_index", os.path.join(HERE, "build-index.py"))
bi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bi)

README = """---
tipo: corso
materia: Materia Uno
anno: 2
cfu: 9
aa: "2025/2026"
stato: in corso
docenti:
  - Ada Lovelace
  - Alan Turing
---
# Materia Uno
"""
BASE = "Corsi/Secondo Anno/Materia Uno/"


def make_tree(root, files):
    for rel, content in files.items():
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(content if isinstance(content, bytes) else content.encode("utf-8"))


FILES = {
    BASE + "README.md": README,
    BASE + "Appunti/02 - Seconda.md": "---\nx: 1\n---\n# Titolo due\n\nuno due tre\n",
    BASE + "Appunti/01 - Prima.md": "senza titolo qui\n",
    BASE + "Esercizi/01 - Prima (Esercizi).md": "# Esercizi della prima\n\na b\n",
    BASE + "Materiale Didattico/Esami/2024-2025/scritto-2025-02-10-testo-e-soluzione.pdf": b"%PDF",
    BASE + "Materiale Didattico/Esami/scritto-2024-06-13-mod2-testo.pdf": b"%PDF",
    BASE + "Materiale Didattico/Esami/Esame.pdf": b"%PDF",
    BASE + "Materiale Didattico/Slide/01.pdf": b"12345",
    "Corsi/Primo Anno/Solo/README.md": "---\nmateria: Solo\nanno: 1\ncfu: 6\naa: \"\"\nstato: solo scheda\ndocenti: []\n---\n",
}


class BuildIndexTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        make_tree(self.tmp.name, FILES)
        self.addCleanup(self.tmp.cleanup)

    def build(self):
        return bi.build(self.tmp.name)

    def course(self, name):
        return next(c for c in self.build()["corsi"] if c["nome"] == name)

    def test_frontmatter_fields(self):
        c = self.course("Materia Uno")
        self.assertEqual(c["path"], "Corsi/Secondo Anno/Materia Uno")
        self.assertEqual((c["anno"], c["cfu"], c["aa"], c["stato"]), (2, 9, "2025/2026", "in corso"))
        self.assertEqual(c["docenti"], ["Ada Lovelace", "Alan Turing"])

    def test_empty_card(self):
        c = self.course("Solo")
        self.assertEqual((c["aa"], c["stato"], c["docenti"]), ("", "solo scheda", []))

    def test_notes_sorted_with_title_and_words(self):
        notes = self.course("Materia Uno")["appunti"]
        self.assertEqual([n["path"] for n in notes], [BASE + "Appunti/01 - Prima.md", BASE + "Appunti/02 - Seconda.md"])
        self.assertEqual(notes[0]["title"], "01 - Prima")
        self.assertEqual(notes[1]["title"], "Titolo due")
        self.assertEqual(notes[1]["words"], 6)  # frontmatter escluso: "# Titolo due uno due tre"

    def test_exercises(self):
        ex = self.course("Materia Uno")["esercizi"]
        self.assertEqual(len(ex), 1)
        self.assertEqual(ex[0]["title"], "Esercizi della prima")

    def test_exam_papers(self):
        t = self.course("Materia Uno")["tracce"]
        self.assertEqual([(x["date"], x["modulo"], x["tipo"]) for x in t],
                         [("2024-06-13", "mod2", "testo"), ("2025-02-10", "", "testo-e-soluzione")])

    def test_slides(self):
        self.assertEqual(self.course("Materia Uno")["slide"],
                         [{"path": BASE + "Materiale Didattico/Slide/01.pdf", "bytes": 5}])

    def test_deterministic(self):
        self.assertEqual(bi.render(self.build()), bi.render(self.build()))
        json.loads(bi.render(self.build()))

    def test_check(self):
        out = os.path.join(self.tmp.name, "indice.json")
        self.assertEqual(bi.main(["--root", self.tmp.name, "--check"]), 1)  # manca
        self.assertEqual(bi.main(["--root", self.tmp.name]), 0)
        self.assertEqual(bi.main(["--root", self.tmp.name, "--check"]), 0)
        make_tree(self.tmp.name, {BASE + "Appunti/03 - Terza.md": "# T\n"})
        self.assertEqual(bi.main(["--root", self.tmp.name, "--check"]), 1)  # vecchio
        self.assertTrue(os.path.exists(out))


if __name__ == "__main__":
    unittest.main()
