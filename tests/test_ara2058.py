import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara2058.core import analyze, band, chart_svg, demo, report, score_item, DEMO_ITEMS
from ara2058.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(demo(), demo())
        self.assertEqual(demo()["count"], 6)
    def test_ranking_sorted(self):
        scores = [r["score"] for r in demo()["items"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
    def test_top_and_average(self):
        d = demo()
        self.assertEqual(d["top"], d["items"][0]["name"])
        self.assertAlmostEqual(d["average"], round(sum(r["score"] for r in d["items"]) / 6, 1), places=1)
    def test_bands(self):
        self.assertEqual(band(90), "high"); self.assertEqual(band(60), "moderate")
        self.assertEqual(band(40), "watch"); self.assertEqual(band(10), "low")
    def test_score_bounds(self):
        for item in DEMO_ITEMS:
            self.assertTrue(0 <= score_item(item) <= 100)
    def test_missing_field_rejected(self):
        with self.assertRaises(ValueError):
            analyze([{"name": "x"}])
    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            analyze([])
    def test_report_languages(self):
        for lang in ("en", "pt", "es"):
            self.assertIn("2026-12-18", report(demo(), lang))
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("#c084fc", chart_svg())
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "items.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(analyze(data["items"])["count"], 6)

class TestTrilingual(unittest.TestCase):
    def test_page_dictionaries_same_keys(self):
        for key in ['subtitle', 'scoreLabel', 'average', 'topItem', 'itemsLabel', 'analyze', 'inputLabel', 'results', 'bandHigh', 'bandModerate', 'bandWatch', 'bandLow', 'privacy', 'limits', 'demoNote', 'fieldA', 'fieldB', 'fieldC', 'errorMsg', 'localOnly']:
            self.assertEqual(PAGE.count(f'"{key}":'), 3, key)
    def test_selector_and_storage(self):
        self.assertIn('data-lang="en"', PAGE); self.assertIn('data-lang="pt"', PAGE); self.assertIn('data-lang="es"', PAGE)
        self.assertIn("localStorage", PAGE); self.assertIn("ara2058-lang", PAGE)
    def test_readmes_exist_and_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text); self.assertIn("README.es.md", text)
            self.assertIn("assets/demo.gif", text)

if __name__ == "__main__":
    unittest.main()
