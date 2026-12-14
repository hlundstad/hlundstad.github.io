"""Sjekker at skjermbildegalleriet på Kvirr-sidene (nb og en) peker på ekte filer."""
import os, re, unittest

ROT = os.path.join(os.path.dirname(__file__), "..", "kvirr")
SIDER = {"nb": "index.html", "en": os.path.join("en", "index.html")}


class Skjermbilder(unittest.TestCase):
    def test_galleri(self):
        for lang, side in SIDER.items():
            html = open(os.path.join(ROT, side), encoding="utf-8").read()
            imgs = re.findall(r'<img src="([^"]*skjermbilder/[^"]+)"[^>]*alt="([^"]+)"', html)
            self.assertEqual(len(imgs), 10, lang)
            for src, alt in imgs:
                self.assertTrue(src.endswith("-%s.webp" % lang), src)
                p = os.path.normpath(os.path.join(ROT, os.path.dirname(side), src))
                self.assertTrue(os.path.exists(p), p)
                self.assertLess(os.path.getsize(p), 100_000, p)
                self.assertGreater(len(alt), 10)
            self.assertIn('id="android"', html)  # Android-delen er beholdt
            self.assertIn("personvern.html", html)


if __name__ == "__main__":
    unittest.main()
