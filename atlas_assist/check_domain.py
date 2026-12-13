import unittest
from domain import EXAMPLE, analyse


class PacingTests(unittest.TestCase):
    def test_borrows_only_surplus(self):
        plan = analyse(EXAMPLE)
        self.assertEqual([r["suggested_frames"] for r in plan["scenes"]], [60, 60])
        self.assertEqual(plan["additional_frames"], 0)

    def test_half_frame_rounds_up_and_subtitles_count(self):
        plan = analyse({**EXAMPLE, "fps": 10, "scenes": [
            {"id": "a", "title": "One", "subtitle": "Two three", "duration": 0.15}
        ]})
        self.assertEqual(plan["original_frames"], 2)
        self.assertEqual(plan["additional_frames"], 13)

    def test_no_plan_when_reading_takes_over_a_minute(self):
        result = analyse({**EXAMPLE, "words_per_minute": 5})
        self.assertEqual(result["over_by_frames"], 288)
        self.assertNotIn("suggested_frames", result["scenes"][0])

    def test_rounded_limit_and_duplicate_scene(self):
        plan = analyse({**EXAMPLE, "fps": 1, "scenes": [
            {"id": "a", "title": "One", "duration": 30.5},
            {"id": "b", "title": "Two", "duration": 29.5}
        ]})
        self.assertTrue(plan["original_exceeds_limit"])
        self.assertEqual(plan["suggested_total_frames"], 60)
        with self.assertRaises(ValueError):
            analyse({**EXAMPLE, "scenes": EXAMPLE["scenes"] * 2})
