# Mathematical foundations: seven modes, 22 presets, 33 collections

[Guide](../README.md) · [Preset tables](../../README.md#from-reaper-to-messiaen)

These calculations explain the menu design. They are not formulas quoted from Messiaen. We work modulo 12, numbering keys from C = 0 to B = 11. Octaves and enharmonic spellings do not affect set membership.

## Count steps, then add semitones

Write the ascending steps through one octave, including the last step back to the starting note. Find the **shortest** group that repeats to make this sequence. For Mode 3 it is `2 1 1`, not `2 1 1 2 1 1 2 1 1`.

- **R** is the number of steps in the group. Moving the first step to the end R times brings the pattern back. An earlier return would imply a shorter group.
- **T** is the sum of those steps in semitones. Moving the collection up T semitones takes each group to the next. Any smaller positive shift preserving the collection would take its first note to another degree with the same pattern, contradicting minimality.

| Scale | Smallest group | Notes N | Repetitions k | Rotations R | Transpositions T |
|---|---|---:|---:|---:|---:|
| Diatonic (comparison) | `2 2 1 2 2 2 1` | 7 | 1 | 7 | 12 |
| Mode 1 | `2` | 6 | 6 | 1 | 2 |
| Mode 2 | `1 2` | 8 | 4 | 2 | 3 |
| Mode 3 | `2 1 1` | 9 | 3 | 3 | 4 |
| Mode 4 | `1 1 3 1` | 8 | 2 | 4 | 6 |
| Mode 5 | `1 4 1` | 6 | 2 | 3 | 6 |
| Mode 6 | `2 2 1 1` | 8 | 2 | 4 | 6 |
| Mode 7 | `1 1 1 2 1` | 10 | 2 | 5 | 6 |

Across the octave, `N = k × R` and `12 = k × T`. Eliminate k:

**R = N × T / 12**

The seven modes contribute 22 patterns and 33 collections. No two families here are rotations of one another: their smallest groups differ even after cyclic shifts.

## Why every reference note gives exactly 22 choices

Mode 2 has three collections of eight notes, or 24 appearances of keys. Transposing all three by one semitone permutes the collections, so every key occurs equally often: 24 / 12 = 2 times. This argument works for every mode. A chosen key belongs to `N × T / 12` collections.

Read each such collection upwards from that key. The successive gaps uniquely recover a rotation. Conversely, building the intervals of a rotation from that key yields one of those collections. That is why the number of presets at a fixed root equals the number of collections containing it.

In the [inverse tables](../../README.md#from-messiaen-to-reaper), each row contains N possible roots split across R columns, with k roots per cell. Each column contains every chromatic key exactly once. Across all modes, 22 presets × 12 roots = 264 settings, many describing the same keys.

## Calculate a transposition from a preset

Take `.1` on C as I. For preset `.j`, add the first `j − 1` intervals of `.1` to obtain the offset **s** of the new starting degree. Let **r** be the chosen root in semitones above C.

**Transposition number = 1 + ((r − s) mod T)**

Use a remainder between 0 and T − 1. Why subtract? Reading from degree j puts the start at s. To place it on r, the whole collection must move by r − s. The final +1 converts zero-based offsets to ordinal numbers.

| Setting | T | s | r | Result |
|---|---:|---:|---:|---|
| `C / 2.2` | 3 | 1 | 0 | 1 + 2 = III |
| `D♭ / 2.2` | 3 | 1 | 1 | 1 + 0 = I |
| `C / 3.2` | 4 | 2 | 0 | 1 + 2 = III |
| `C / 3.3` | 4 | 2 + 1 | 0 | 1 + 1 = II |
| `A / 4.3` | 6 | 1 + 1 | 9 | 1 + 1 = II |

For the reverse lookup, choose transposition number **q** and a preset. Its roots are all keys `r ≡ s + q − 1 (mod T)`. For Mode 2, II with `2.2`, start at 1 + 2 − 1 = 2 and add 3 repeatedly: D, F, A♭, B.

## Check the formula against the scale file

Run `python3 validate_scales.py` first. Then run the following Python from the repository root. It compares each predicted transposition with the actual nonzero positions of the preset in the `.reascale` file.

```python
from validate_scales import CELLS, read_scales

errors = []
rows = read_scales(errors)
assert not errors, errors

def keys(preset, root):
    code = rows[preset][1]
    return frozenset((root + i) % 12 for i, digit in enumerate(code) if digit != '0')

collections = set()
for root in range(12):
    choices = set()
    for preset in rows:
        mode, j = map(int, preset.split('.'))
        group = CELLS[mode - 1]
        offset = (root - sum(group[:j - 1])) % sum(group)
        actual = keys(preset, root)
        assert actual == keys(f'{mode}.1', offset)
        choices.add(actual)
    assert len(choices) == 22
    collections.update(choices)
assert len(collections) == 33
```

> [!NOTE]
> This checks pitch membership, not how REAPER maps degree labels when [transposing MIDI](../../transpose_experiments.md).
