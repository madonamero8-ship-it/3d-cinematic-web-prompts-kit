"""Automated verification suite for 3d-cinematic-web-prompts-kit."""

from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_DEMOS = [
    "demos/01-kinetic-ai-hero.html",
    "demos/02-isometric-saas-city.html",
    "demos/03-luxury-product-spotlight.html",
    "demos/04-arabic-editorial-magazine.html",
    "demos/05-neural-particle-globe.html",
    "demos/06-interactive-bento-studio.html",
]


class TagStructureParser(HTMLParser):
    """Lightweight HTML5 structure inspector."""

    def __init__(self) -> None:
        super().__init__()
        self.tags: list[str] = []
        self.html_attrs: dict[str, str | None] = {}
        self.has_title = False
        self.has_style = False
        self.has_script = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append(tag)
        if tag == "html":
            self.html_attrs = dict(attrs)
        elif tag == "title":
            self.has_title = True
        elif tag == "style":
            self.has_style = True
        elif tag == "script":
            self.has_script = True


class TestCinematicWebPromptsKit(unittest.TestCase):
    def test_required_repo_files_and_identity(self) -> None:
        for rel in ("README.md", "AGENTS.md", "LICENSE", "index.html", "prompts/prompts.json"):
            path = ROOT / rel
            self.assertTrue(path.exists(), f"Missing required file: {rel}")
            self.assertGreater(path.stat().st_size, 100, f"File too small: {rel}")

        for doc in ("README.md", "AGENTS.md"):
            content = (ROOT / doc).read_text(encoding="utf-8")
            self.assertIn("Eng. Ibrahim Elghazaly", content)
            self.assertIn("إبراهيم الغزالي", content)
            self.assertIn("https://tantajobs.com", content)
            self.assertIn("https://tantajobs.com/projects", content)
            self.assertIn("+20 109 803 0332", content)

        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", license_text)

    def test_prompts_json_schema_and_bilingual_completeness(self) -> None:
        prompts_path = ROOT / "prompts/prompts.json"
        data = json.loads(prompts_path.read_text(encoding="utf-8"))
        self.assertIn("prompts", data)
        self.assertEqual(len(data["prompts"]), 6)

        found_demos = []
        for entry in data["prompts"]:
            for key in (
                "id",
                "slug",
                "demo_file",
                "category",
                "tech_stack",
                "palette",
                "title_en",
                "title_ar",
                "tagline_en",
                "tagline_ar",
                "prompt_en",
                "prompt_ar",
                "customization_variables",
            ):
                self.assertIn(key, entry, f"Missing key {key} in prompt {entry.get('id')}")

            self.assertGreater(len(entry["prompt_en"]), 200)
            self.assertGreater(len(entry["prompt_ar"]), 180)
            self.assertRegex(entry["title_ar"], r"[\u0600-\u06FF]", "Arabic title must contain Arabic text")
            self.assertRegex(entry["prompt_ar"], r"[\u0600-\u06FF]", "Arabic prompt must contain Arabic text")
            self.assertGreaterEqual(len(entry["palette"]), 3)
            self.assertTrue((ROOT / entry["demo_file"]).exists(), f"Demo file not found: {entry['demo_file']}")
            found_demos.append(entry["demo_file"])

        self.assertEqual(found_demos, EXPECTED_DEMOS)

    def test_all_html_demos_valid_and_interactive(self) -> None:
        for rel in ["index.html", *EXPECTED_DEMOS]:
            html_path = ROOT / rel
            self.assertTrue(html_path.exists(), f"Missing HTML file: {rel}")
            raw = html_path.read_text(encoding="utf-8")

            self.assertTrue(raw.lstrip().lower().startswith("<!doctype html>"), f"Missing DOCTYPE in {rel}")
            self.assertIn('charset="UTF-8"', raw, f"Missing UTF-8 charset in {rel}")
            self.assertIn("viewport", raw, f"Missing viewport meta in {rel}")
            self.assertIn("addEventListener", raw, f"Expected interactive JS listeners in {rel}")

            parser = TagStructureParser()
            parser.feed(raw)
            self.assertTrue(parser.has_title, f"Missing <title> in {rel}")
            self.assertTrue(parser.has_style, f"Missing <style> in {rel}")
            self.assertTrue(parser.has_script, f"Missing <script> in {rel}")
            self.assertIn("body", parser.tags, f"Missing <body> in {rel}")

            # Verify no broken local hrefs
            for href in re.findall(r'href="([^"]+)"', raw):
                if href.startswith(("http://", "https://", "#", "mailto:", "tel:")) or "${" in href:
                    continue
                target = (html_path.parent / href).resolve()
                self.assertTrue(target.exists(), f"Broken relative link '{href}' in {rel}")

    def test_arabic_editorial_demo_rtl_and_arabic_copy(self) -> None:
        editorial = (ROOT / "demos/04-arabic-editorial-magazine.html").read_text(encoding="utf-8")
        parser = TagStructureParser()
        parser.feed(editorial)
        self.assertEqual(parser.html_attrs.get("dir"), "rtl")
        self.assertEqual(parser.html_attrs.get("lang"), "ar")
        self.assertIn("مجلة آفاق الذكاء", editorial)

    def test_gallery_index_references_all_demos_and_prompt_vault(self) -> None:
        index_html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("prompts/prompts.json", index_html)
        for demo in EXPECTED_DEMOS:
            self.assertIn(demo, index_html, f"index.html must reference {demo}")


if __name__ == "__main__":
    unittest.main()
