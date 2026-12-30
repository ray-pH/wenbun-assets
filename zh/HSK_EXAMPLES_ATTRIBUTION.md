# HSK example sentences

`zh_hsk_example_sentences.json` is adapted from the HSK Sentences Audio dataset by its contributors, revision `593509c64a8a052f9f30538ca4c4f5b3a2cef281`: https://github.com/no7z/hsk-sentences-audio

The dataset is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Sentence pinyin incorporates data from [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict), also CC BY-SA 4.0. See the upstream [attribution](https://github.com/no7z/hsk-sentences-audio/blob/593509c64a8a052f9f30538ca4c4f5b3a2cef281/ATTRIBUTION.md).

The pack selects sentence text, translation, pinyin, levels and token spellings and builds a word index. It does not include audio. Levels are the upstream 2021 vocabulary-based levels, not official sentence grades. The upstream dataset has not been fully reviewed by native speakers.

To regenerate, check out the upstream revision and run `python scripts/build_hsk_examples.py /path/to/dist/sentences.json zh/zh_hsk_example_sentences.json`. The token index is a lookup aid, not a guarantee that a sentence teaches every indexed word or sense.
