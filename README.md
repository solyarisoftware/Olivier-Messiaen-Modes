# Olivier Messiaen Modes

Play and edit Olivier Messiaen’s **seven modes of limited transposition** in [REAPER](https://www.reaper.fm/). Start with a short melody, try a different bass note, or find out which chords you can play without leaving a mode.

[Quick start](#quick-start) · [First listen](#first-listen) · [The seven modes](#the-seven-modes) · [Rotation vs. transposition](#rotation-vs-transposition) · [Why 22 presets?](#why-22-presets-for-33-transpositions) · [From REAPER to Messiaen](#from-reaper-to-messiaen) · [From Messiaen to REAPER](#from-messiaen-to-reaper) · [Further reading](#further-reading)

## Who was Olivier Messiaen?

Olivier Messiaen (1908–1992) was a French composer and organist. He heard colours in combinations of sounds and spent years listening to birds, writing down their songs and weaving them into his music.

He was also fascinated by symmetry. A rhythm could sound the same read backwards. A scale could land on the same set of notes when shifted up by less than an octave. In his 1944 treatise *Technique de mon langage musical*, Messiaen described seven scales with this second property: his **modes of limited transposition**.

You can hear one of their possibilities right in REAPER. How many different major chords can you play without changing the scale? Try [Mode 2](#mode-2) and listen to what happens when you let one of those chords linger.

## Quick start

Both formats contain the same 22 presets. The files define the allowed pitches; the tool decides what happens when you play or draw a note outside the scale.

| To… | Use | Files |
|---|---|---|
| Snap notes while editing in the MIDI Editor | Key Snap | [Olivier-Messiaen-Modes.reascale](Olivier-Messiaen-Modes.reascale) |
| Move incoming notes into the scale as you play | ReaControlMIDI → Snap to scale | The same `.reascale` file |
| Silence out-of-scale keys (**Block**) or redirect them to nearby pitches (**Remap**) | JS: MIDI Snap To Key | [ix_scales](ix_scales/) — one `.txt` per preset |

**Try C and preset `2.1`.** In the piano roll, load the `.reascale` file and enable Key Snap. On a keyboard, put JS: MIDI Snap To Key before your instrument and select C and the `2.1` text file. Play C♯ and then D: **Block** gives you one attack, **Remap** gives you C♯ twice. The editor does not filter live input or sync its settings with the effect.

[Playing and recording](recording_and_editing.md) · [Make your own scale](reascale_format.md) · [Harp glissandi](harp_glissandi.md) · [Changelog](CHANGELOG.md)

> [!IMPORTANT]
> **Updating an older installation?** Replace the `.reascale` file and the `6.4` IX file if you use them. See the [update instructions](CHANGELOG.md#updating-your-reaper-files).

![Messiaen modes in the REAPER MIDI Editor](img/screenshot.png)

## First listen

Keep **C** and **`2.1`** selected. Play or draw these five notes slowly, holding the last one a little longer:

```text
C   D♭   E♭   E   G
```

Now play the same phrase over a low C. Repeat it over a low E♭ instead. Does the last G sound equally settled both times?

You’ve just explored two ways of hearing the same **mode**. For now, think of a mode as a family of scales with a distinctive pattern of distances between notes. You can use those notes one at a time for a melody or together for chords. REAPER’s **root** tells the preset where to lay out the pattern. It doesn’t tell you which note to start on or what to play in the bass.

### Try a different pattern

Keep C selected, switch to **`2.2`** and play the second line. Use the same rhythm for both.

```text
2.1    C   D♭   E♭   E   G
2.2    C   D    E♭   F   A♭
```

Listen to the first step. C to D♭ is a **half step** (one semitone): the very next piano key, black or white. C to D is a **whole step** (two semitones). Both patterns alternate half and whole steps, but they begin differently. Both belong to Mode 2.

## The seven modes

In REAPER, choose a **mode** from the menu, then a **preset** within it. The first number tells you the mode: `3.1`, `3.2` and `3.3` all belong to Mode 3. Start with `.1` in each family and keep C as your reference while you compare them.

| Mode | Presets | Notes per octave | What to listen for |
|---|---|---:|---|
| [1](#mode-1) | `1.1` | 6 | The whole-tone scale. Every step is the same size. |
| [2](#mode-2) | `2.1`–`2.2` | 8 | The octatonic scale. Short and long steps alternate. |
| [3](#mode-3) | `3.1`–`3.3` | 9 | Play C–D–E♭–E. Repeat that shape starting on E. |
| [4](#mode-4) | `4.1`–`4.4` | 8 | Play C–D♭–D, then listen to the wider jump to F. |
| [5](#mode-5) | `5.1`–`5.3` | 6 | Compare C–D♭–F with Mode 4. What happens when you leave out D? |
| [6](#mode-6) | `6.1`–`6.4` | 8 | Two whole steps, then two half steps. Compare with Mode 2. |
| [7](#mode-7) | `7.1`–`7.5` | 10 | Almost every piano key is available. Listen for the gaps where E and B♭ would be. |

> [!TIP]
> **Want to keep playing?** Jump to the [preset tables](#from-messiaen-to-reaper) or the [listening guide](usage_and_influences.md). To understand why some modes have more presets than others, start with the two versions of Mode 2 you just played.

## Rotation vs. transposition

A **rotation** changes where you begin reading a repeating pattern of steps. A **transposition** moves every note by the same distance. For example, move C–D♭–E♭ up one semitone and you get D♭–D–E. The steps stay the same.

> [!NOTE]
> In `C / 2.2`, **C** is REAPER’s reference note, **2** is Messiaen’s mode, and **.2** selects the second interval pattern in this project. The suffix is **not** Messiaen’s transposition number. `.1` is the reference pattern; each subsequent preset moves the first interval to the end of the pattern.

## Why 22 presets for 33 transpositions?

Messiaen’s modes repeat a short group of intervals. Transpose the whole-tone scale by moving every note up two semitones and you get the same set of keys within the octave. Mode 2 returns to the same notes after three semitones. This is what makes their transpositions *limited*. Here we count notes within the octave: C♯ and D♭ are the same piano key, and all octaves of C count as one note.

A musician at the keyboard might ask a different question: **which of those collections include the note I want to keep?** For example, only two of Mode 2’s three transpositions contain C. The two presets `2.1` and `2.2` give you exactly those two choices when REAPER’s root is C.

Across the seven modes, **22** collections contain C. The same count holds for any other reference note. By changing the reference note you can reach all **33** collections.

To read the table, imagine playing up each scale until the steps start repeating. Write `1` for a half step and `2` for a whole step. In `2.1` you play `1 2 1 2 1 2 1 2`, so the shortest pattern is just `1 2`.

| Mode | Repeating steps (semitones) | Notes | Distinct rotations | Distinct transpositions |
|---|---|---:|---:|---:|
| [1](#mode-1) | `2` | 6 | 1 | 2 |
| [2](#mode-2) | `1 2` | 8 | 2 | 3 |
| [3](#mode-3) | `2 1 1` | 9 | 3 | 4 |
| [4](#mode-4) | `1 1 3 1` | 8 | 4 | 6 |
| [5](#mode-5) | `1 4 1` | 6 | 3 | 6 |
| [6](#mode-6) | `2 2 1 1` | 8 | 4 | 6 |
| [7](#mode-7) | `1 1 1 2 1` | 10 | 5 | 6 |
| **Total** | | | **22** | **33** |

**Count the steps** in the smallest group to get the number of distinct rotations. **Add the semitones** to get the number of distinct transpositions. Mode 4, for instance, has four steps spanning six semitones. Each group repeats to fill the octave.

## Does each rotation create a new mode?

**Not in Messiaen’s catalogue.** A rotation changes where you begin reading a cycle of intervals. A mode, in this guide, is one of Messiaen’s seven families. The two presets `2.1` and `2.2` are both ways to play Mode 2.

Why the confusion? Think of the white keys. Reading them from C gives the Ionian interval pattern; reading them from D gives the Dorian pattern. All seven starting notes give different patterns. But starting a melody on D alone does not make it sound Dorian.

Now read the eight notes of **Mode 2, first transposition** from each possible starting point:

| Start on | C | D♭ | E♭ | E | F♯ | G | A | B♭ |
|---|---|---|---|---|---|---|---|---|
| First step (semitones) | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| Matching preset | `2.1` | `2.2` | `2.1` | `2.2` | `2.1` | `2.2` | `2.1` | `2.2` |

Eight starting notes, **two interval patterns, one collection**. From C and E♭ you hear the same sequence of steps. From D♭ the cycle begins with a whole step instead of a half step. Messiaen treats all three readings as the same mode in the same transposition. In example 316 he compares two starting degrees; in 317 different voices start on different degrees at the same time.

### Three things to try in Mode 2

Start each experiment from `C / 2.1`. The numbers I, II and III below label Messiaen’s successive transpositions, starting at **I = +0 semitones**.

| What you do | REAPER setting | Notes read from the reference note | Transposition |
|---|---|---|---|
| Start here | `C / 2.1` | C D♭ E♭ E F♯ G A B♭ | I |
| Start on the next degree, keeping the notes | `D♭ / 2.2` | D♭ E♭ E F♯ G A B♭ C | I |
| Keep C, change the interval pattern | `C / 2.2` | C D E♭ F F♯ A♭ A B | III |
| Move every note up one semitone | `D♭ / 2.1` | D♭ D E F G A♭ B♭ B | II |

For the first experiment, you can simply **leave `C / 2.1` selected and play from D♭**. The alternative setting describes the same keys from D♭. To bring that pattern back to C, move it down one semitone. In a cycle of three semitones, −1 gives the same collection as +2. That is why `C / 2.2` gives you **III**, not II.

**Listen over a low C.** Play E–G–B♭ above it with `2.1`, then F–A♭–B with `2.2`. The bass stays put while each upper voice rises a semitone. Now play only C–E♭–F♯–A. Those four notes belong to both collections. A preset controls which notes are available, not which note sounds like home.

## From REAPER to Messiaen

**With REAPER’s root set to C**, read across the row for your mode. For example, `C / 4.2` gives Mode 4, transposition VI. The last column lists the transpositions you cannot select while keeping C as the reference note.

| Mode | `.1` | `.2` | `.3` | `.4` | `.5` | Without C |
|---|---|---|---|---|---|---|
| [1](#mode-1) | I | — | — | — | — | II |
| [2](#mode-2) | I | III | — | — | — | II |
| [3](#mode-3) | I | III | II | — | — | IV |
| [4](#mode-4) | I | VI | V | II | — | III, IV |
| [5](#mode-5) | I | VI | II | — | — | III, IV, V |
| [6](#mode-6) | I | V | III | II | — | IV, VI |
| [7](#mode-7) | I | VI | V | IV | II | III |

For any other root, find it in your preset’s column below. These tables are calculated from the interval patterns, not reproduced from the treatise. We take each `.1` pattern on C as I and count upwards by semitones. The Roman numerals label collections, not scale degrees or chords.

## From Messiaen to REAPER

Choose a mode and a transposition **row**. Pick **one** note in that row as REAPER’s root and use the preset at the top of its column. Every choice in the row allows the same keys. For instance, [Mode 2, II](#mode-2) can be selected as `D♭ / 2.1` or `D / 2.2`, even though neither preset gives II on C.

Each mode has two tables. The first shows the full interval sequence for each rotation, including the last step back to the octave. The second lists the possible roots for each transposition. Read all the note names across a row of the second table to get the complete collection. Equivalent settings here mean the same allowed pitches, not necessarily the same [MIDI Transpose behaviour](transpose_experiments.md).

[Mode 1](#mode-1) · [Mode 2](#mode-2) · [Mode 3](#mode-3) · [Mode 4](#mode-4) · [Mode 5](#mode-5) · [Mode 6](#mode-6) · [Mode 7](#mode-7)

### Mode 1

The whole-tone scale. All six starting notes in a row give the same interval pattern.

**6 notes · 1 rotation · 2 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `1.1` | `2 2 2 2 2 2` | Reference pattern (only rotation) |

| Transposition | `1.1` |
|---|---|
| I | C, D, E, F♯, A♭, B♭ |
| II | D♭, E♭, F, G, A, B |

### Mode 2

The octatonic scale. `2.1` starts with a half step, `2.2` with a whole step. In each row, each group of four notes forms a diminished seventh chord.

**8 notes · 2 rotations · 3 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `2.1` | `1 2 1 2 1 2 1 2` | Reference pattern |
| `2.2` | `2 1 2 1 2 1 2 1` | First left rotation |

| Transposition | `2.1` | `2.2` |
|---|---|---|
| I | C, E♭, F♯, A | D♭, E, G, B♭ |
| II | D♭, E, G, B♭ | D, F, A♭, B |
| III | D, F, A♭, B | C, E♭, F♯, A |

**Try one row without changing presets.** Keep `C / 2.1` selected and play the major triads on C, E♭, F♯ and A. All four fit. Give one bass note more time, then try leaving the centre unsettled. Compare Messiaen’s discussion in Chapter XVII, examples 358–359.

### Mode 3

Each group of three possible roots in a cell forms an augmented triad. The whole step moves from the beginning of `3.1` to the end of `3.2`.

**9 notes · 3 rotations · 4 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `3.1` | `2 1 1 2 1 1 2 1 1` | Reference pattern |
| `3.2` | `1 1 2 1 1 2 1 1 2` | First left rotation |
| `3.3` | `1 2 1 1 2 1 1 2 1` | Second left rotation |

| Transposition | `3.1` | `3.2` | `3.3` |
|---|---|---|---|
| I | C, E, A♭ | D, F♯, B♭ | E♭, G, B |
| II | D♭, F, A | E♭, G, B | C, E, A♭ |
| III | D, F♯, B♭ | C, E, A♭ | D♭, F, A |
| IV | E♭, G, B | D♭, F, A | D, F♯, B♭ |

### Mode 4

In Modes 4–7, each pair of roots in a cell is a tritone apart. In Mode 4, listen for the minor third among the half steps.

**8 notes · 4 rotations · 6 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `4.1` | `1 1 3 1 1 1 3 1` | Reference pattern |
| `4.2` | `1 3 1 1 1 3 1 1` | First left rotation |
| `4.3` | `3 1 1 1 3 1 1 1` | Second left rotation |
| `4.4` | `1 1 1 3 1 1 1 3` | Third left rotation |

| Transposition | `4.1` | `4.2` | `4.3` | `4.4` |
|---|---|---|---|---|
| I | C, F♯ | D♭, G | D, A♭ | F, B |
| II | D♭, G | D, A♭ | E♭, A | C, F♯ |
| III | D, A♭ | E♭, A | E, B♭ | D♭, G |
| IV | E♭, A | E, B♭ | F, B | D, A♭ |
| V | E, B♭ | F, B | C, F♯ | E♭, A |
| VI | F, B | C, F♯ | D♭, G | E, B♭ |

### Mode 5

**Truncation** changes the collection by removing notes. Compare row I here with row I of Mode 4: take away D and A♭ and you get Mode 5. Each half of the octave loses the corresponding note, preserving the tritone symmetry. See Chapter XVI, examples 345 and 347.

**6 notes · 3 rotations · 6 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `5.1` | `1 4 1 1 4 1` | Reference pattern |
| `5.2` | `4 1 1 4 1 1` | First left rotation |
| `5.3` | `1 1 4 1 1 4` | Second left rotation |

| Transposition | `5.1` | `5.2` | `5.3` |
|---|---|---|---|
| I | C, F♯ | D♭, G | F, B |
| II | D♭, G | D, A♭ | C, F♯ |
| III | D, A♭ | E♭, A | D♭, G |
| IV | E♭, A | E, B♭ | D, A♭ |
| V | E, B♭ | F, B | E♭, A |
| VI | F, B | C, F♯ | E, B♭ |

### Mode 6

Like Mode 2, Mode 6 has eight notes. Instead of alternating whole and half steps, `6.1` groups them in pairs.

**8 notes · 4 rotations · 6 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `6.1` | `2 2 1 1 2 2 1 1` | Reference pattern |
| `6.2` | `2 1 1 2 2 1 1 2` | First left rotation |
| `6.3` | `1 1 2 2 1 1 2 2` | Second left rotation |
| `6.4` | `1 2 2 1 1 2 2 1` | Third left rotation |

| Transposition | `6.1` | `6.2` | `6.3` | `6.4` |
|---|---|---|---|---|
| I | C, F♯ | D, A♭ | E, B♭ | F, B |
| II | D♭, G | E♭, A | F, B | C, F♯ |
| III | D, A♭ | E, B♭ | C, F♯ | D♭, G |
| IV | E♭, A | F, B | D♭, G | D, A♭ |
| V | E, B♭ | C, F♯ | D, A♭ | E♭, A |
| VI | F, B | D♭, G | E♭, A | E, B♭ |

### Mode 7

Each row leaves out just two notes, a tritone apart. In row I the missing notes are E and B♭.

**10 notes · 5 rotations · 6 transpositions**

| Preset ID | Intervals in semitones | Rotation |
|---|---|---|
| `7.1` | `1 1 1 2 1 1 1 1 2 1` | Reference pattern |
| `7.2` | `1 1 2 1 1 1 1 2 1 1` | First left rotation |
| `7.3` | `1 2 1 1 1 1 2 1 1 1` | Second left rotation |
| `7.4` | `2 1 1 1 1 2 1 1 1 1` | Third left rotation |
| `7.5` | `1 1 1 1 2 1 1 1 1 2` | Fourth left rotation |

| Transposition | `7.1` | `7.2` | `7.3` | `7.4` | `7.5` |
|---|---|---|---|---|---|
| I | C, F♯ | D♭, G | D, A♭ | E♭, A | F, B |
| II | D♭, G | D, A♭ | E♭, A | E, B♭ | C, F♯ |
| III | D, A♭ | E♭, A | E, B♭ | F, B | D♭, G |
| IV | E♭, A | E, B♭ | F, B | C, F♯ | D, A♭ |
| V | E, B♭ | F, B | C, F♯ | D♭, G | E♭, A |
| VI | F, B | C, F♯ | D♭, G | D, A♭ | E, B♭ |

## Validate the scale files

Run `python3 validate_scales.py` from the repository root (Python 3.8+, no dependencies). The script derives each rotation from its repeating intervals and checks both files against the expected notes, not just against each other. It also checks the menu structure, labels, IX filenames and the current [degree numbering convention](reascale_format.md). It does not launch REAPER or test its Transpose command.

## Further reading

**[Exploring Messiaen’s modes](docs/README.md)** — Start with [rotation and transposition](docs/theory/rotations_and_transpositions.md), compare [diatonic and symmetric modes](docs/theory/diatonic_and_symmetric_modes.md), or [derive the preset tables](docs/theory/mathematical_foundations.md). For sources, see the [reading guide to Messiaen’s treatise](docs/research/messiaen_reading_guide.md) and the [Cockos forum history](docs/research/cockos_forum_history.md).

- [Harp glissandi in Messiaen’s modes](harp_glissandi.md) — Which modes fit a single pedal setting? Try three MIDI examples and compare a harp glissando with a full octatonic run.
- [Recording and editing](recording_and_editing.md) — Choose between Input FX and Track FX.
- [Scale formats](reascale_format.md) — Build a scale by hand and compare two ways to label degrees.
- [Transpose experiments](transpose_experiments.md) — Why did two different nine-note runs produce the same six pitches in REAPER? Compare the MIDI results and try the test files.
- [Chords in modes](chords_in_modes.md) — Explore chord suggestions from Lokasenna’s Theory Helper and check them against the scale.
- [Chord formulas](chords.md) and [interval tables](intervals_table.md) — Translate between degrees and semitones.
- [Listening guide](usage_and_influences.md) — Compare whole-tone and octatonic passages and explore further listening.

## References

Olivier Messiaen, *Technique de mon langage musical* (Alphonse Leduc, 1944). The [scanned edition](https://monoskop.org/images/5/50/Messiaen_Olivier_The_Technique_of_My_Musical_Language.pdf) combines John Satterfield’s English translation of the text (1956) with the musical examples in French.

- **Chapter XVI, §3**, vol. I, p. 59; vol. II, p. 50 (PDF pp. 56 and 125). Examples 312–315 count transpositions; 316–317 change starting degrees within the first transposition.
- **Chapter XVI, §§4–5**, vol. I, pp. 60–62. See examples 329–333 for Mode 3 and 341–349 for truncations and Modes 4 and 5.
- **Chapter XVII, §1**, vol. I, p. 64. Examples 358–361 explore the relationship between a collection and the tonal centre a listener hears.

[REAPER forum discussion](https://forum.cockos.com/showthread.php?p=2807260#post2807260) · [Mode of limited transposition on Wikipedia](https://en.wikipedia.org/wiki/Mode_of_limited_transposition)

Rick Beato’s introductory YouTube video:

[![Rick Beato's introductory youtube video](https://img.youtube.com/vi/nCXxV7eDEPc/0.jpg)](https://www.youtube.com/watch?v=nCXxV7eDEPc)

## 🙏 Status / How to contribute

The scale files are checked against the interval patterns. The chord collection and the comparison of Transpose behaviour are works in progress.

Contributions and suggestions are welcome. Please [open an issue](https://github.com/solyarisoftware/Olivier-Messiaen-Modes/issues) with your REAPER version, root, rotation and the notes you expected to hear.

You can also contact me via email (giorgio.robino@gmail.com).

**IF YOU LIKE THE PROJECT, PLEASE ⭐️STAR THIS REPOSITORY TO SHOW YOUR SUPPORT!**

## License

[MIT](LICENSE.md) — Copyright (c) 2027 Giorgio Robino.

Use it, change it, ship it; just keep the copyright notice. The `.reascale` file and the
documents here are meant to be reused.

[Back to top](#olivier-messiaen-modes)

---
