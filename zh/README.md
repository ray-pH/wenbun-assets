# Mandarin reading alternatives

## HSK 2026 core dictionary coverage

`zh_dict.json` includes every word in the 2026 HSK decks, so built-in decks can use the core dictionary without enabling the larger optional dictionary. Entries added for these decks were sourced from the bundled CC-CEDICT-derived `zh_cc_cedict_array.json`; selected traditional-spelling aliases retain the corresponding simplified entry. Run `python3 zh/test_hsk_2026_core.py` from the repository root to check coverage and required fields.

## Alternative readings

`zh_mandarin_alternatives.json` is a small, manually curated supplement to `zh_dict.json`, not a complete pronunciation dictionary. It covers selected common polyphonic characters and words. The existing dictionary remains authoritative for the first displayed reading: neither its `pinyin_num` nor its `pinyin` is changed by this supplement.

The JSON is an object keyed by the exact simplified spelling used in `zh_dict.json`. Each value is a nonempty array of additional readings, in suggested display order. Each reading has three strings:

- `pinyin_num`: space-separated numbered pinyin syllables, e.g. `"bian4 yi2"`; tone 5 denotes the neutral tone.
- `pinyin`: corresponding tone-marked pinyin, e.g. `"biàn yí"`.
- `meaning`: a brief English sense associated with this *alternative*, not a replacement for the primary dictionary definition.

For example, `便宜` keeps `pian2 yi5` / `pián yi` from `zh_dict.json` first, followed by the supplement's `bian4 yi2` / `biàn yí`. Consumers must explicitly load this file and append its readings after the primary; existing consumers are unchanged. Missing keys mean no curated alternatives are provided, not that no alternatives exist. Do not automatically substitute an alternative in a sentence: pronunciation depends on sense and context. The primary dictionary's meanings can combine senses for different readings (and occasionally do not match its primary reading), so they must not be treated as a verified per-reading gloss. Cantonese readings are outside this supplement's scope.

The curation uses the existing `zh_dict.json`, `zh_cc_cedict_array.json` (derived from [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict)), and `zh_makemeahanzi.jsonl` (from [Make Me a Hanzi](https://github.com/skishore/makemeahanzi)) as starting points, with short sense labels added for disambiguation. The CC-CEDICT-derived asset has merged definitions and retains only one reading per spelling; the Make Me a Hanzi data supplies few multiple-reading arrays. Consequently neither can be used to reconstruct all alternative readings reliably, and this supplement is deliberately selective rather than generated from those merged definitions. Variants, regional readings, rarer senses, and most words are not comprehensively covered.

Run `python3 zh/test_mandarin_alternatives.py` from the repository root to check the supplement's structure and its relationship to the primary dictionary.
