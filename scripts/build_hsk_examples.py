#!/usr/bin/env python3
"""Build the HSK example pack from the pinned upstream dist/sentences.json."""
import json
import sys
from collections import defaultdict
from pathlib import Path

SOURCE_REVISION = '593509c64a8a052f9f30538ca4c4f5b3a2cef281'


def build(source):
    words = defaultdict(list)
    examples = {}
    for row in source:
        identifier = row['id']
        if identifier in examples:
            raise ValueError(f'duplicate sentence id: {identifier}')
        text = row['chinese']
        english = row['translation']['en']
        tokens = list(dict.fromkeys(t['word'] for t in row['tokens'] if t.get('word') and t['word'] in text))
        examples[identifier] = {
            'source': 'hsk-sentences-audio',
            'chinese': text,
            'traditional': row['traditional'],
            'english': english,
            'pinyin': row['pinyin'],
            'hskLevel': row['hsk_level'],
            'tokens': tokens,
        }
        for word in tokens:
            words[word].append(identifier)
    return {
        'version': 1,
        'sources': {
            'hsk-sentences-audio': {
                'name': 'HSK Sentences Audio contributors',
                'url': 'https://github.com/no7z/hsk-sentences-audio',
                'revision': SOURCE_REVISION,
                'license': 'CC BY-SA 4.0',
                'licenseUrl': 'https://creativecommons.org/licenses/by-sa/4.0/',
                'attribution': 'HSK Sentences Audio contributors; pinyin incorporates CC-CEDICT data.',
                'changes': 'Selected text fields and token spellings; built a word index.',
            },
        },
        'words': dict(sorted(words.items())),
        'examples': examples,
    }


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Usage: build_hsk_examples.py upstream-dist-sentences.json output.json')
    data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    Path(sys.argv[2]).write_text(json.dumps(build(data), ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
