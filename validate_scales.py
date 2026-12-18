"""Check this collection against Messiaen's seven interval patterns (Python 3.8+)."""

import re
import sys
from itertools import accumulate
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCALES = ROOT / 'Olivier-Messiaen-Modes.reascale'
IX = ROOT / 'ix_scales'

# Smallest repeating interval groups, in semitones, in the order used in README.md.
CELLS = [(2,), (1, 2), (2, 1, 1), (1, 1, 3, 1), (1, 4, 1),
         (2, 2, 1, 1), (1, 1, 1, 2, 1)]
SHARP_DEGREES = '112234455667'  # Repository convention, not a REAPER requirement.


def rotations():
    for mode, cell in enumerate(CELLS, 1):
        steps = cell * (12 // sum(cell))
        for shift in range(len(cell)):
            intervals = steps[shift:] + steps[:shift]
            offsets = list(accumulate(intervals[:-1], initial=0))
            yield f'{mode}.{shift + 1}', intervals, offsets


def read_scales(errors):
    rows = {}
    menus = set()
    menu = None
    for number, line in enumerate(SCALES.read_text(encoding='utf-8-sig').splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        where = f'{SCALES.name}:{number}'
        header = re.fullmatch(r'2\s+"Messiaen Mode ([1-7])"', line)
        scale = re.fullmatch(r'0\s+"([1-7]\.[1-5]) - ([1-4 ]+)"\s+([0-9A-C]{12})', line)
        if header and menu is None and header[1] not in menus:
            menu = header[1]
            menus.add(menu)
        elif line == '-2' and menu:
            menu = None
        elif line == '-1' and menu:
            continue
        elif scale and scale[1][0] == menu:
            key, label, code = scale.groups()
            if key in rows:
                errors.append(f'{where}: duplicate {key}')
            rows[key] = (tuple(map(int, label.split())), code)
        else:
            errors.append(f'{where}: unexpected entry or wrong submenu: {line}')
    if menu:
        errors.append(f'Unclosed submenu: {menu}')
    return rows


def main():
    errors = []
    rows = read_scales(errors)
    files = set(IX.glob('*.txt'))
    count = 0
    for key, steps, offsets in rotations():
        count += 1
        if key not in rows:
            errors.append(f'{key}: missing .reascale entry')
        else:
            label, code = rows.pop(key)
            if label != steps:
                errors.append(f'{key}: expected intervals {steps}, got {label}')
            actual = [i for i, char in enumerate(code) if char != '0']
            expected = ''.join(d if i in offsets else '0' for i, d in enumerate(SHARP_DEGREES))
            if actual != offsets:
                errors.append(f'{key}: expected offsets {offsets}, got {actual} in .reascale')
            elif code != expected:
                errors.append(f'{key}: expected degree labels {expected}, got {code}')

        path = IX / (key + ' - ' + '  '.join(map(str, steps)) + '.txt')
        if path not in files:
            errors.append(f'Missing ix_scales/{path.name}')
            continue
        files.remove(path)
        # Universal newlines accept LF and CRLF, but not a trailing blank record.
        if path.read_text(encoding='utf-8') != '\n'.join(map(str, offsets)):
            errors.append(f'{key}: expected IX offsets {offsets}, one per line, no final newline')

    errors.extend(f'Unexpected .reascale entry: {key}' for key in sorted(rows))
    errors.extend(f'Unexpected IX file: {path.name}' for path in sorted(files))
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'OK: {len(CELLS)} modes, {count} rotations; .reascale and ix_scales match.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
