#!/usr/bin/env python3
"""Check that every 2026 HSK deck word has a usable core dictionary entry."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Hsk2026CoreDictionaryTest(unittest.TestCase):
    def test_all_levels(self):
        dictionary = json.loads((ROOT / 'zh/zh_dict.json').read_text(encoding='utf-8'))
        fields = ('meaning', 'pinyin_num', 'pinyin', 'jyutping')
        for level in range(1, 8):
            words = (ROOT / f'decks/hsk{level}-v3.0_2026.txt').read_text(encoding='utf-8').splitlines()
            missing = []
            incomplete = []
            for word in filter(None, words):
                entry = dictionary.get(word)
                if entry is None:
                    missing.append(word)
                elif not all(isinstance(entry.get(key), str) and entry[key].strip() for key in fields):
                    incomplete.append(word)
            with self.subTest(level=level):
                self.assertTrue(words, 'Deck is empty')
                self.assertFalse(missing, f'Missing core entries: {missing}')
                self.assertFalse(incomplete, f'Incomplete core entries: {incomplete}')


if __name__ == '__main__':
    unittest.main()
