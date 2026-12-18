# TODO

## REAPER MIDI Editor — Transpose

- [ ] Reproduce [schwa’s 2011 example](https://forum.cockos.com/showpost.php?p=838727&postcount=2) on REAPER 7.86/x64, or record the installed version if it has changed. Can a pitch that belongs to both scales move when only its source label changes?

Use two independent copies of a single D (MIDI 62). In **Transpose MIDI → From scale**, set both roots to C and the octave offset to zero. Check the two scale names before confirming each pass. Do not feed the first result into the second test.

| Pass | Source pattern | Destination pattern | Prediction from the 2011 post | Measured MIDI |
|---|---|---|---|---|
| A | `109030050000` | `192300050000` | 61 (D♭) | Pending |
| B | `102030050000` | `192300050000` | 62 (D) | Pending |

Read back the MIDI pitches, record the version and results in [Transpose experiments](transpose_experiments.md), and compare them with the Mode 3 observations before revising the common-pitch hypothesis.
