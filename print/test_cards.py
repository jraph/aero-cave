import json
import unittest
from pathlib import Path

from cards import render


class PrintTests(unittest.TestCase):
    def setUp(self):
        self.cards = json.loads(Path(__file__).with_name("example.json").read_text())

    def test_repeatable(self):
        data = render(self.cards)
        self.assertTrue(data.startswith(b"%PDF"))
        self.assertEqual(data, render(self.cards))

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            render(self.cards * 2)

    def test_long_label(self):
        self.cards[0]["title"] = "W" * 60
        with self.assertRaisesRegex(ValueError, "column"):
            render(self.cards)

    def test_collision(self):
        self.cards[1]["marks"].append([91, "Close", "local"])
        with self.assertRaisesRegex(ValueError, "overlap"):
            render(self.cards)

    def test_overflow(self):
        for card in self.cards:
            card["sections"] *= 15
            with self.assertRaisesRegex(ValueError, "too many"):
                render([card])

    def test_embedded_symbols(self):
        data = render(self.cards)
        self.assertIn(b"/FontFile2", data)
        self.assertIn(b"DejaVuSans-Bold", data)
        self.assertIn(b"/ToUnicode", data)

    def test_missing_glyph(self):
        self.cards[0]["title"] = "✈ " + chr(0x10ffff)
        with self.assertRaisesRegex(ValueError, "unsupported U"):
            render(self.cards)

    def test_no_shrink(self):
        self.cards[0]["sections"][0][1][0][1] = ["Δ" * 65]
        with self.assertRaisesRegex(ValueError, "column at 9 pt"):
            render(self.cards)

    def test_cluster_at_bottom(self):
        from cards import leader_positions
        self.assertEqual(list(leader_positions([83, 84, 528, 529])), [83, 96, 516, 529])
        with self.assertRaisesRegex(ValueError, "Too many"):
            list(leader_positions([83]*36))

    def test_dense_tape(self):
        ref = self.cards[1]
        ref.update(leaders=True, bands=[[0, 55, "#007744"]])
        ref["marks"].append([91, "Close", "local"])
        self.assertTrue(render([ref]).startswith(b"%PDF"))
        ref["bands"][0][1] = 101
        with self.assertRaisesRegex(ValueError, "outside scale"):
            render([ref])

    def test_note_resolution(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "kb").mkdir()
            path = root / "kb" / "sample.md"
            self.cards[0]["notes"] = ["sample-id"]
            with self.assertRaisesRegex(ValueError, "missing"):
                render(self.cards, root)
            text = "#### Example\n<!-- id: sample-id | level: ME -->\n"
            path.write_text(text, encoding="utf-8")
            self.assertIn(b"kb/sample.md#L2", render(self.cards, root))
            path.write_text(text*2, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "ambiguous"):
                render(self.cards, root)
