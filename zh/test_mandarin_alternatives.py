#!/usr/bin/env python3
"""Validate the curated Mandarin alternatives against the primary dictionary."""

import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load(name):
    with (HERE / name).open(encoding="utf-8") as file:
        return json.load(file, object_pairs_hook=unique_object)


class AlternativesTest(unittest.TestCase):
    def test_schema_and_primary_readings(self):
        primary = load("zh_dict.json")
        alternatives = load("zh_mandarin_alternatives.json")
        self.assertTrue(alternatives)
        for word, readings in alternatives.items():
            with self.subTest(word=word):
                self.assertIn(word, primary)
                self.assertIsInstance(readings, list)
                self.assertTrue(readings)
                seen = {primary[word]["pinyin_num"].replace("0", "5").lower()}
                for reading in readings:
                    self.assertEqual(set(reading), {"pinyin_num", "pinyin", "meaning"})
                    self.assertTrue(all(isinstance(v, str) and v.strip() for v in reading.values()))
                    self.assertRegex(reading["pinyin_num"], r"^[a-züv:]+[1-5]( [a-züv:]+[1-5])*$")
                    self.assertEqual(len(reading["pinyin_num"].split()), len(reading["pinyin"].split()))
                    normalized = reading["pinyin_num"].lower()
                    self.assertNotIn(normalized, seen)
                    seen.add(normalized)

    def test_representative_readings(self):
        primary = load("zh_dict.json")
        alternatives = load("zh_mandarin_alternatives.json")
        for word, first, extra in [("行", "xing2", "hang2"), ("得", "de0", "dei3"),
                                   ("便宜", "pian2 yi5", "bian4 yi2")]:
            with self.subTest(word=word):
                self.assertEqual(primary[word]["pinyin_num"], first)
                self.assertIn(extra, [reading["pinyin_num"] for reading in alternatives[word]])


if __name__ == "__main__":
    unittest.main()
