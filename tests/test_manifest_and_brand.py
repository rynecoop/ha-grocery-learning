"""Keep the published integration manifest and brand image Hassfest-compliant."""
import json
from pathlib import Path
import unittest

from PIL import Image

COMPONENT = Path(__file__).resolve().parents[1] / "custom_components/grocery_learning"


class ManifestAndBrandTests(unittest.TestCase):
    def test_manifest_key_order(self):
        manifest = json.loads((COMPONENT / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(list(manifest), ["domain", "name", *sorted(set(manifest) - {"domain", "name"})])

    def test_standard_brand_image_dimensions(self):
        for name in ("icon.png", "logo.png"):
            with self.subTest(name=name), Image.open(COMPONENT / "brand" / name) as image:
                self.assertEqual(image.format, "PNG")
                self.assertTrue(128 <= min(image.size) <= 256, f"{name}: {image.size}")
                image.verify()
