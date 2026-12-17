"""Offline integrity check for the NOVA 0.5 motion sample."""
import hashlib
import json
from pathlib import Path


def verify():
    folder = Path(__file__).resolve().parent
    record = json.loads((folder / 'manifest.json').read_text(encoding='utf-8'))
    files = ('assembly.mp4', 'frames.jpg', 'preview.webp')
    for filename in files:
        content = (folder / filename).read_bytes()
        if hashlib.sha256(content).hexdigest() != record['sha256'][filename]:
            raise ValueError('Digest mismatch for ' + filename)
    first = 1
    for n, scene in enumerate(record['shots'], 1):
        start, last = scene['frames']
        if start != first or start > last or scene['shot'] != n:
            raise ValueError('Unexpected cut at shot ' + str(n))
        first = last + 1
    if len(record['shots']) != 6 or record['frames'] != first - 1 or first != 169:
        raise ValueError('Incorrect shot or frame count')
    if record['frame_rate'] != 24:
        raise ValueError('Unexpected frame rate')
    print('Hashes match for 3 files. Six shots, 168 frames, 7 seconds at 24 fps.')


if __name__ == '__main__':
    verify()
