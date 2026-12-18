# TODO

## Several possible tonal centres within one collection

- [ ] Explore what Messiaen means by “in the atmosphere of several tonalities at once, without polytonality” (*The Technique of My Musical Language*, Chapter XVII, §1, p. 64). Start with examples 358–361 and compare example 363, where the transposition changes.
- [ ] For all seven modes, compare the major and minor triads and dominant sevenths available on each preset’s reference note. Identify chords shared between transpositions. Distinguish our calculations from Messiaen’s examples.
- [ ] Add a listening exercise to [Chords in modes](chords_in_modes.md): first change the bass or phrasing within one collection, then keep a pedal while changing collections. A possible chord root is not necessarily a perceived tonal centre.

## REAPER MIDI Editor — Transpose

- [ ] Reproduce [schwa’s 2011 example](https://forum.cockos.com/showpost.php?p=838727&postcount=2) on REAPER 7.86/x64, or record the installed version if it has changed. Can a pitch that belongs to both scales move when only its source label changes?

Use two independent copies of a single D (MIDI 62). In **Transpose MIDI → From scale**, set both roots to C and the octave offset to zero. Check the two scale names before confirming each pass. Do not feed the first result into the second test.

| Pass | Source pattern | Destination pattern | Prediction from the 2011 post | Measured MIDI |
|---|---|---|---|---|
| A | `109030050000` | `192300050000` | 61 (D♭) | Pending |
| B | `102030050000` | `192300050000` | 62 (D) | Pending |

Read back the MIDI pitches, record the version and results in [Transpose experiments](transpose_experiments.md), and compare them with the Mode 3 observations before revising the common-pitch hypothesis.
