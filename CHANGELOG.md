# Changelog

## Unreleased

- Added a guided first listen and two-way lookup tables for REAPER presets and Messiaen’s transpositions. The `.reascale` comments now give the correspondence for C. No presets or menu labels changed.
- Added a [companion guide](docs/README.md) with keyboard exercises, mathematical checks, a reading guide to the treatise and a history of the Cockos discussions.

- [Transpose experiments](transpose_experiments.md): measured MIDI results in REAPER 7.86, musical examples, earlier Cockos forum reports and a [test file for Modes 7 and 3](examples/transpose-modes-7-3.reascale). No changes to the main scale definitions.

## 2026-12-18 — Scale corrections and practical guides

### Fixed

- **Mode 6.4, both formats:** the previous files agreed with each other but encoded a different seven-note scale instead of the expected eight-note rotation. The corrected offsets are `0 1 3 5 6 7 9 11` (C, C♯, D♯, F, F♯, G, A, B with root C). The `.reascale` pattern changed from `102034405060` to `110204450607`.
- **Mode 7.2, `.reascale` only:** corrected the label at offset 2 from `1` to `2` (`111034455067` → `112034455067`). This aligns the labels with the collection's sharp-based convention. The allowed pitches and IX file are unchanged.
- Corrected the first left rotation of Mode 2 to **2.2** in the README. Replaced the outdated 6.4 chord screenshot in the guide with examples based on the corrected pitches.

### Updating your REAPER files

Back up any local customizations first. Update only the formats you use:

1. **MIDI Editor / ReaControlMIDI:** replace [Olivier-Messiaen-Modes.reascale](Olivier-Messiaen-Modes.reascale) and reload it in the scale menu. Check the root and rotation in each tool.
2. **JS: MIDI Snap To Key:** replace the file beginning with `6.4` in the REAPER resource folder under `Data/ix_scales` with the [corrected text file](ix_scales/6.4%20-%201%20%202%20%202%20%201%20%201%20%202%20%202%20%201.txt). Load it in a fresh instance of the effect. See [IX setup](ix_scales/README.md).

Replacing a scale file does not rewrite MIDI notes already recorded in an item.

### Added and improved

- [Quick start](README.md) and [recording guide](recording_and_editing.md): choose Key Snap, ReaControlMIDI or JS: MIDI Snap To Key. Compare Block and Remap, and decide whether to record the original or filtered performance.
- [Scale format guide](reascale_format.md): build a pentatonic scale by hand, convert Mode 6.4 between formats and distinguish pitch membership from degree labels.
- [Transpose comparison](examples/transpose-mode-2.reascale): four test entries for comparing two numbering conventions in REAPER. The main collection still uses sharp-based labels. See the [subsequent MIDI tests](transpose_experiments.md).
- [Harp glissandi](harp_glissandi.md): pedal settings, enharmonic unisons and playable examples across the seven modes.
- [Chord formulas](chords.md), [interval notation](intervals_table.md) and [listening notes](usage_and_influences.md): clarified voicings, corrected examples and separated sourced analyses from suggestions for further study.
- [Validator](validate_scales.py): run `python3 validate_scales.py` to check the 22 rotations in each format against the seven interval patterns.

## 2026-10-25

- Added the [MIT license](LICENSE.md).

## 2024-10-04

- Updated the recording and editing guide to explain playing and recording with **VST: ReaControlMIDI (Cockos)** and Snap to scale. Made a minor README correction.

## 2024-09-16

- Added the IX scale files for JS: MIDI Snap To Key.

## 2024-09-15 — Version 0.5

- Updated scale names and added all distinct rotations of the seven modes.

## 2024-09-06 — Version 0.1

- First version, with the original position of each mode and no additional rotations.
