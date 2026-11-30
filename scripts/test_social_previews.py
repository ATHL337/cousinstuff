import copy
import io
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image
from social_previews import approval_lines, generate, render, safe_source, SIZE


class PreviewTests(unittest.TestCase):
    def row(self):
        return {"title": "Marry Me Chicken", "subtitle": "Pre-War Love Story Edition",
                "permalink": "/recipes/example/", "image": "/img/recipes/example.jpg",
                "socialPhoto": True,
                "rads": {"model": "approval", "scoreDisplay": "100", "approved": 6,
                         "evaluated": 6, "household": 6, "notification": "Everyone liked that"}}

    def test_states(self):
        row = self.row()
        self.assertTrue(approval_lines(row)["notification"])
        row["rads"].update(approved=2, evaluated=2, notification="")
        self.assertEqual(approval_lines(row)["sample"], "2/6 family members evaluated")
        self.assertFalse(approval_lines(row)["notification"])
        row["rads"].update(approved=0, scoreDisplay="0")
        self.assertEqual(approval_lines(row)["score"], "0")
        row["rads"].update(notification="Everyone liked that")
        with self.assertRaises(ValueError):
            approval_lines(row)
        for state in ("legacy", "unscored"):
            row["rads"]["model"] = state
            self.assertIsNone(approval_lines(row))

    def test_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            row = self.row()
            hero = p / "img/recipes/example.jpg"
            hero.parent.mkdir(parents=True)
            Image.new("RGB", (900, 700), "#ab6438").save(hero)
            original = hero.read_bytes()
            page = p / "recipes/example/index.html"
            page.parent.mkdir(parents=True)
            initial = ('<link rel=canonical href=https://example.com/recipes/example/>'
                       '<meta property=og:image content=https://example.com/img/recipes/example.jpg>'
                       '<meta name=twitter:image content=https://example.com/img/recipes/example.jpg>'
                       '<script type=application/ld+json>{"image":"original"}</script>'
                       '<img src=/img/recipes/example.jpg>')
            page.write_text(initial)
            other = copy.deepcopy(row)
            other["socialPhoto"] = False
            other["permalink"] = "/recipes/other/"
            other_page = p / "recipes/other/index.html"
            other_page.parent.mkdir()
            other_page.write_text(initial)
            (p / "recipes/index.json").write_text(json.dumps([row, other]))
            self.assertEqual(generate(p), 1)
            cards = list((p / "img/og/generated").glob("*.jpg"))
            self.assertEqual(len(cards), 1)
            with Image.open(cards[0]) as img:
                self.assertEqual(img.size, SIZE)
            self.assertLessEqual(cards[0].stat().st_size, 500 * 1024)
            after = page.read_text()
            self.assertIn("https://example.com/img/og/generated/", after)
            self.assertIn("Everyone liked that", after)
            self.assertIn('{"image":"original"}', after)
            self.assertIn('<img src=/img/recipes/example.jpg>', after)
            self.assertEqual(other_page.read_text(), initial)
            self.assertEqual(hero.read_bytes(), original)
            self.assertEqual(generate(p), 1)
            self.assertEqual(page.read_text(), after)
            self.assertEqual(list((p / "img/og/generated").glob("*.jpg")), cards)
            row["image"] = "/img/recipes/default.png"
            with self.assertRaises(ValueError):
                safe_source(p, row)
            row["image"] = "/img/recipes/missing.jpg"
            with self.assertRaises(ValueError):
                safe_source(p, row)


if __name__ == "__main__":
    unittest.main()
