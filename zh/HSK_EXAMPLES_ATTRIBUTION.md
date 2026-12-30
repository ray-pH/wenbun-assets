# Combined Mandarin example sentences

`zh_combined_example_sentences.json` contains:

- Tatoeba sentence pairs from the Wenbun assets revision `615a8a3c215da9c93ebb14c7be6020952cda07a2`, snapshot 2026-12-19. Each Chinese and English sentence retains its Tatoeba ID, contributor and license (CC BY 2.0 FR or CC0). See https://tatoeba.org/ and the license URLs in the data.
- HSK Sentences Audio by its contributors, revision `593509c64a8a052f9f30538ca4c4f5b3a2cef281`: https://github.com/no7z/hsk-sentences-audio. Its dataset is [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); sentence pinyin incorporates [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict) data. See the upstream [attribution](https://github.com/no7z/hsk-sentences-audio/blob/593509c64a8a052f9f30538ca4c4f5b3a2cef281/ATTRIBUTION.md).

Changes: selected HSK text fields and token spellings, built a word index, and ordered HSK examples ahead of existing Tatoeba examples. HSK candidates are sorted by their vocabulary level, sentence length, then ID; the existing Tatoeba order is retained. This is a difficulty heuristic, not an assessment of naturalness or relevance. No audio is included. Levels are the upstream 2021 vocabulary-based levels, not official sentence grades. The upstream dataset has not been fully reviewed by native speakers.

To regenerate, obtain the pinned upstream `dist/sentences.json` and the old Tatoeba pack `zh/zh_example_sentences.json` from the Wenbun assets revision above, then run:

```
python scripts/build_hsk_examples.py upstream-sentences.json tatoeba-examples.json zh/zh_combined_example_sentences.json
```

The token index is a lookup aid, not a guarantee that a sentence teaches every indexed word or sense. The `sentences` field on Tatoeba entries retains the original `[id, author, text, license]` pair unchanged.
