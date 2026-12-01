"""Verify the deliverable format and typography safety margins."""
import unittest
from PIL import Image, ImageDraw, ImageFont
from compose import HERE, TEXT


class CoverTest(unittest.TestCase):
    def test_deliverable_images(self):
        for name, size in [("cover.png", (900, 383)), ("thumbnail.png", (360, 153))]:
            with self.subTest(name=name), Image.open(HERE / name) as image:
                self.assertEqual(image.format, "PNG")
                self.assertEqual(image.size, size)
                self.assertEqual(image.mode, "RGB")
                image.verify()

    def test_text_stays_inside_safe_area_and_left_of_subject(self):
        draw = ImageDraw.Draw(Image.new("RGB", (900, 383)))
        for text, position, size, font, _ in TEXT:
            with self.subTest(text=text):
                left, top, right, bottom = draw.textbbox(position, text, font=ImageFont.truetype(font, size))
                self.assertGreaterEqual(left, 45)
                self.assertGreaterEqual(top, 20)
                self.assertLessEqual(right, 405)
                self.assertLessEqual(bottom, 363)


if __name__ == "__main__":
    unittest.main()
