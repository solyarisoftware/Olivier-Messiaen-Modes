# TODO

## Several possible tonal centres within one collection

- [ ] Explore what Messiaen means by “in the atmosphere of several tonalities at once, without polytonality” (*The Technique of My Musical Language*, Chapter XVII, §1, p. 64). Start with examples 358–361 and compare example 363, where the transposition changes.
- [ ] For all seven modes, compare the major and minor triads and dominant sevenths available on each preset’s reference note. Identify chords shared between transpositions. Distinguish our calculations from Messiaen’s examples.
- [ ] Add a listening exercise to [Chords in modes](chords_in_modes.md): first change the bass or phrasing within one collection, then keep a pedal while changing collections. A possible chord root is not necessarily a perceived tonal centre.

## Truncation and relationships between modes

- [ ] Write `docs/theory/truncations.md`. Start with [Chapter XVI, examples 341–349](docs/research/messiaen_reading_guide.md). Show how removing D and A♭ from Mode 4, I gives Mode 5, I while preserving tritone symmetry.
- [ ] Compare all 33 collections as sets of pitch classes. For each inclusion, name both transpositions and provide a REAPER setting for each. Check the counterexample: `C / 7.1` contains `C / 2.2` but not `C / 2.1`.
- [ ] Draw an inclusion diagram and distinguish calculated relationships from derivations explicitly described by Messiaen. Link the page from the [guide](docs/README.md).

## Interactive Mode Explorer — offline HTML

- [ ] Build `tools/mode_explorer.html` as a standalone page that opens locally without REAPER, a server or a network connection. Start with `C / 2.1`. Use the [preset tables](README.md#from-messiaen-to-reaper) and [mapping formula](docs/theory/mathematical_foundations.md) as references.
- [ ] **REAPER view:** choose a reference note and preset. Show the mode, full interval sequence, repeating group, symmetry period in semitones and resulting transposition.
- [ ] **Messiaen view:** choose a mode and transposition. Show every equivalent root/preset pair. Let the user switch views without changing the selected collection.
- [ ] Show the pitches on a keyboard and a chromatic circle. Distinguish the reference note, allowed notes, shared notes and an optional independent bass pedal using labels as well as colour. Support keyboard navigation.
- [ ] Add playback and stop controls. Compare ascending scales and chords with or without a sustained pedal. Keep the pedal independent of the scale filter so an outside bass note is possible.
- [ ] Implement the three operations below. Reset to `C / 2.1` before each test. After **two** rotations within the collection the result should be `E♭ / 2.1`, not `C / 2.1`.

| Action from `C / 2.1` | Expected setting | Mode 2 transposition |
|---|---|---|
| Start on the next degree, keeping the collection | `D♭ / 2.2` | I |
| Rotate the pattern, keeping the reference note | `C / 2.2` | III |
| Transpose up one semitone | `D♭ / 2.1` | II |

- [ ] Verify all 264 settings against the `.reascale` file: 22 distinct collections per reference note and 33 overall. Check that reverse lookup lists every equivalent setting exactly once.
- [ ] **Harmonic view:** after the harmony study, add playable major, minor and diminished triads, seventh chords and a comparison of common notes and chords between transpositions. Do not equate chord roots with perceived tonal centres.

## Community discussions

- [ ] Decide whether to enable GitHub Discussions. Draft questions on rotations versus modes, 22 presets versus 33 transpositions, harmonic ambiguity and feedback on the explorer. Link each to its guide or experiment.
- [ ] Consider a follow-up on the [Cockos forum](docs/research/cockos_forum_history.md). Review drafts before posting and bring useful findings back into versioned Markdown so they remain available offline.

## Private research archive

- [ ] Choose separate private storage for research materials that may be synchronised between computers. Keep scans, OCR, working images and private drafts out of this public repository.
- [ ] Inventory the original files before copying. Verify the copies on the second computer and retain the originals. Keep public source links and page references in the [reading guide](docs/research/messiaen_reading_guide.md).

## REAPER MIDI Editor — Transpose

- [ ] Reproduce [schwa’s 2011 example](https://forum.cockos.com/showpost.php?p=838727&postcount=2) on REAPER 7.86/x64, or record the installed version if it has changed. Can a pitch that belongs to both scales move when only its source label changes?

Use two independent copies of a single D (MIDI 62). In **Transpose MIDI → From scale**, set both roots to C and the octave offset to zero. Check the two scale names before confirming each pass. Do not feed the first result into the second test.

| Pass | Source pattern | Destination pattern | Prediction from the 2011 post | Measured MIDI |
|---|---|---|---|---|
| A | `109030050000` | `192300050000` | 61 (D♭) | Pending |
| B | `102030050000` | `192300050000` | 62 (D) | Pending |

Read back the MIDI pitches, record the version and results in [Transpose experiments](transpose_experiments.md), and compare them with the Mode 3 observations before revising the common-pitch hypothesis.
