#!/usr/bin/env python3
"""Build a combined example pack from pinned HSK and Tatoeba assets."""
import json
import sys
from collections import defaultdict
from pathlib import Path

HSK_REVISION = '593509c64a8a052f9f30538ca4c4f5b3a2cef281'
TATOEBA_REVISION = '615a8a3c215da9c93ebb14c7be6020952cda07a2'


def build(hsk, tatoeba):
    words = defaultdict(list)
    examples = {}
    for raw_id, pair in tatoeba['examples'].items():
        identifier = f'tatoeba:{raw_id}'
        examples[identifier] = {'source': 'tatoeba', 'sentences': pair}
    for word, ids in tatoeba['words'].items():
        for raw_id in ids:
            identifier = f'tatoeba:{raw_id}'
            if identifier not in examples:
                raise ValueError(f'missing Tatoeba example: {identifier}')
            words[word].append(identifier)
    hsk_words = defaultdict(list)
    for row in hsk:
        identifier = f'hsk:{row["id"]}'
        if identifier in examples:
            raise ValueError(f'duplicate sentence id: {identifier}')
        text = row['chinese']
        tokens = list(dict.fromkeys(t['word'] for t in row['tokens'] if t.get('word') and t['word'] in text))
        examples[identifier] = {
            'source': 'hsk-sentences-audio', 'originalId': row['id'],
            'chinese': text, 'traditional': row['traditional'],
            'english': row['translation']['en'], 'pinyin': row['pinyin'],
            'hskLevel': row['hsk_level'], 'tokens': tokens,
        }
        for word in tokens:
            hsk_words[word].append(identifier)
    for word, ids in hsk_words.items():
        # Lower vocabulary levels and shorter sentences are easier to approach.
        # This does not assess naturalness, translation or sense relevance.
        ids.sort(key=lambda key: (examples[key]['hskLevel'], len(examples[key]['chinese']), key))
        words[word] = ids + words[word]
    return {
        'version': 1,
        'sources': {
            'tatoeba': {
                'name': 'Tatoeba contributors', 'url': 'https://tatoeba.org/',
                'snapshot': tatoeba['snapshot'], 'revision': TATOEBA_REVISION,
                'licenses': tatoeba['licenses'],
                'attribution': 'Each sentence contains its own contributor and license.',
            },
            'hsk-sentences-audio': {
                'name': 'HSK Sentences Audio contributors',
                'url': 'https://github.com/no7z/hsk-sentences-audio',
                'revision': HSK_REVISION, 'license': 'CC BY-SA 4.0',
                'licenseUrl': 'https://creativecommons.org/licenses/by-sa/4.0/',
                'attribution': 'HSK Sentences Audio contributors; pinyin incorporates CC-CEDICT data.',
                'changes': 'Selected text fields and token spellings; built and ranked a word index.',
            },
        },
        'words': dict(sorted(words.items())), 'examples': examples,
    }


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit('Usage: build_hsk_examples.py upstream-sentences.json tatoeba-examples.json output.json')
    hsk, tatoeba = (json.loads(Path(p).read_text(encoding='utf-8')) for p in sys.argv[1:3])
    Path(sys.argv[3]).write_text(json.dumps(build(hsk, tatoeba), ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
