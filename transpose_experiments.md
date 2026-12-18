# Transposing Messiaen’s modes in REAPER

**Can you change the colour of a melody without losing a step in the line?** In REAPER 7.86 we transposed an ascending nine-note run from C Mode 3.1 to C Mode 3.2. All nine notes landed inside the destination scale, but the MIDI item contained only six different pitches. Starting with a fresh 3.2 run and going the other way gave **exactly the same MIDI sequence**.

This page reports MIDI Editor experiments, not a specification of REAPER's internal algorithm. The [main scale collection](Olivier-Messiaen-Modes.reascale) is unchanged. The numbered test scales live in [examples](examples/).

## Which musical idea do you want to keep?

Imagine a short ostinato in C Mode 3.1: **C – D – E♭ – E**. Repeat it with the same rhythm and accents, but change the pitches. Three quite different variations are possible:

| Musical goal | Operation | Result |
|---|---|---|
| Move the figure up a whole tone without changing its shape | Add two semitones to every note | D – E – F – F♯ |
| Keep the first four steps of the scale, but now in C Mode 3.2 | Match first to first, second to second, and so on | C – D♭ – D – E |
| Keep notes shared by both scales and move E♭ down to D | Use the first four notes of the measured 3.1 → 3.2 result | C – D – D – E |

**All three lines fit C Mode 3.2.** They do not tell the same musical story. The first preserves the distances between notes. The second keeps the run climbing from C. The third turns a step into a repeated attack, which can make a useful rhythmic accent.

### Choosing a tool in REAPER

| If you want to… | Try… | Listen for… |
|---|---|---|
| Move a phrase into another register or double it an octave higher | **Transpose MIDI → Semitones**, with scale snapping off | The same intervals in a different register |
| Recolour a melody, ostinato or arpeggio over the same bass | **Transpose MIDI → From scale / To scale**, keeping the root fixed | Pitches that stay put, repeated notes and changes of contour |
| Keep an exact pattern of scale positions, e.g. `1–3–5–3` | Write out the corresponding destination degrees, or use an explicit degree mapping | Whether each voice or step still has its own pitch |
| Constrain new notes as you draw them | **Key Snap** in the MIDI Editor | Changing the menu alone does not rewrite an existing phrase |
| Omit or redirect out-of-scale notes while playing | **JS: MIDI Snap To Key → Block / Remap** | Missing attacks versus repeated pitches; this is a [different process](recording_and_editing.md) |

For a chord, two voices landing on one pitch can thin out the harmony. In a fast run, the same effect can interrupt the climb. On a [pedal harp](harp_glissandi.md), two attacks on the same pitch may be exactly what two adjacent strings would produce. Judge the result against the gesture you want, not just against the list of allowed notes.

## The clearest result: Mode 3 in both directions

We used **sequential labels**: the first included note is `1`, the second `2`, through `9`. Both scales have nine pitches. No degree is missing or repeated in either definition.

```text
0 "3.1 sequential" 102340567089
0 "3.2 sequential" 123045607890
```

Each column below is one attack, in time order. MIDI 60 is C. We used two independent inputs, **not** a round trip on the same transformed notes.

```text
Position          1   2   3   4   5   6   7   8   9

3.1 input        60  62  63  64  66  67  68  70  71
3.2 by position  60  61  62  64  65  66  68  69  70
REAPER 3.1→3.2   60  62  62  64  66  66  68  70  70

3.2 input        60  61  62  64  65  66  68  69  70
3.1 by position  60  62  63  64  66  67  68  70  71
REAPER 3.2→3.1   60  62  62  64  66  66  68  70  70
```

**Follow the D (62).** It is the second note of 3.1 but the third note of 3.2. Matching by position would move D down to D♭ going forward, and up to E♭ going back. Instead D stayed on D in both tests. E♭ moved down to meet it in one direction; D♭ moved up to meet it in the other.

The same thing happened around F♯ and B♭. The events remained separate in time, with the same start positions, lengths and velocities in the two outputs. **Nine attacks, six distinct pitches** does not mean that REAPER deleted three notes.

| Pitch | C | D♭ | D | E♭ | E | F | F♯ | G | A♭ | A | B♭ | B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C 3.1 | ● | | ● | ● | ● | | ● | ● | ● | | ● | ● |
| C 3.2 | ● | ● | ● | | ● | ● | ● | | ● | ● | ● | |
| Shared | ● | | ● | | ● | | ● | | ● | | ● | |

The six shared pitches are **C – D – E – F♯ – A♭ – B♭**, the whole-tone scale **C Mode 1.1**. In these two tests, the distinct output pitches were precisely the intersection of the two inputs. This is not a general rule for every pair of scales.

> [!TIP]
> **Try it as a composition exercise.** Play 3.1 ascending, repeat with the measured result, then play the full 3.2 ascending. You can use the whole-tone middle phrase as a bridge: the three repeated pitches become points of emphasis before the line opens out again.

## Does the numbering in a `.reascale` file matter?

Yes. For **Mode 2** we kept the same input and the same allowed pitches in each source/destination pair, changing only the [degree labels](reascale_format.md#degree-numbering-key-snap-vs-transpose). Pair A uses the collection's sharp-based labels, which can repeat. Pair B assigns a different label to each successive pitch.

| Pair | 2.1 source | 2.2 destination |
|---|---|---|
| A — sharp-based | `110230450660` | `102204405607` |
| B — sequential | `120340560780` | `102304506708` |

```text
Input 2.1       60 61 63 64 66 67 69 70
A1 → A2         60 60 63 63 66 68 69 69
B1 → B2         60 62 63 65 66 68 69 71
2.2 by position 60 62 63 65 66 68 69 71
```

Both passes produced notes inside 2.2. Only B preserved all eight positions. Each bar was repeated twice with the same result. **Sequential numbering helped here, but it did not prevent the Mode 3 collisions.** That's why the test files are separate from the main collection.

## All measured results

**Position matches** counts how many attacks landed on the same ordinal degree in the destination. It is a musical comparison, not a REAPER pass/fail criterion. **Distinct** counts different MIDI pitches in one ascending pass, excluding the next octave's C.

| From → To | Labels | Output MIDI notes in order | Position matches | Distinct |
|---|---|---|---:|---:|
| 2.1 → 2.2 | Sharp-based | `60 60 63 63 66 68 69 69` | 5/8 | 5 |
| 2.1 → 2.2 | Sequential | `60 62 63 65 66 68 69 71` | 8/8 | 8 |
| 3.1 → 3.2 | Sequential | `60 62 62 64 66 66 68 70 70` | 6/9 | 6 |
| 3.2 → 3.1 | Sequential | `60 62 62 64 66 66 68 70 70` | 6/9 | 6 |
| 7.1 → 7.2 | Sequential | `60 61 62 64 65 66 67 68 70 71` | 10/10 | 10 |
| 7.1 → 7.5 | Sequential | `60 61 62 63 64 66 67 68 69 70` | 10/10 | 10 |
| 7.2 → 7.5 (provisional) | Sequential | `60 61 62 64 64 66 67 68 70 70` | 8/10 | 8 |

**Mode 7:** the tenth label is `A`. In 7.1 → 7.2 the tenth pitch stays at B (71), so that test alone tells us little about the label. In the direct 7.1 → 7.5 test it moved to B♭ (70), as expected. The provisional 7.2 → 7.5 pass used the output of the previous 7.1 → 7.2 pass. The source menu was not independently checked before confirmation, so it needs a fresh test.

## What the evidence supports

- **Measured:** all outputs fit their stated destinations. In the two controlled Mode 3 runs, all six shared pitches stayed fixed, including three whose ordinal positions changed. The other three notes each landed on an already-used pitch.
- **Working explanation:** for these pairs, retaining common pitches and moving the others to their corresponding sequential degrees predicts the observed sequential results. In the successful Mode 2 and direct Mode 7 examples, the shared pitches already occupied the same positions, so those cases cannot distinguish the two explanations.
- **Not established:** that REAPER always favours common pitches, that this is a bug, or that the same behaviour applies with different roots, unequal scale sizes or out-of-scale inputs. We tested the native editor command, not the live MIDI effects.

## Has anyone reported this before?

**Repeated pitches have been discussed on the Cockos forum since 2011.** The sources below describe related behaviour, but we did not find a published reproduction of this exact nine-to-nine, two-direction Mode 3 result.

- [Xasman, *New Reascale File*, post 56, 24 February 2011](https://forum.cockos.com/showthread.php?p=692138#post692138) asked for an option to avoid consecutive repeated pitches after scale transposition, particularly when reducing seven or eight notes to five or six. Here both scales have **nine** available pitches.
- [schwa, *Reascale format*, post 2, 31 October 2011](https://forum.cockos.com/showpost.php?p=838727&postcount=2) explained that the numbers are used when transposing. With destination `192300050000`, a D labelled `9` in `109030050000` moves down a semitone, whereas D labelled `2` in `102030050000` stays put. **D is available in the destination in both cases.** This historical example is a reason not to turn our common-pitch observation into a universal rule. We haven't repeated that particular example on 7.86.
- [MusoBob, *Moving Notes Under Notes*](https://forum.cockos.com/showthread.php?p=2009258) described stacked chord notes after reducing seven notes to three. That is a different situation from consecutive attacks in a monophonic run.

REAPER's bundled `Data/sample.reascale` distinguishes the nonzero positions used for snapping from the labels used when transposing. It does not specify how to resolve every conflict between pitch membership and degree position.

## Reproduce the experiment

**Setup:** REAPER 7.86/x64 on Windows, MIDI Editor → **Transpose notes…** (action `40759`), C to C, +0 octaves. The controlled Mode 3 runs used one bar of 4/4 at 120 BPM, nine evenly spaced non-overlapping notes, velocity 72 and no humanization. We read the MIDI events back from the takes, not from audio or the keyboard highlight.

1. Use a scratch track with no MIDI processing. Load [Mode 2 A/B](examples/transpose-mode-2.reascale) or [sequential Modes 7 and 3](examples/transpose-modes-7-3.reascale) in the editor's scale menu.
2. Start from a fresh, independent MIDI item for each direction. Enter the source pitches below in order. Don't include the octave above the root. Disable Key Snap while entering notes if it would alter them.
3. Set Key Snap to C and the **source** scale. Verify the input pitches. Open **Transpose notes…** with only the test item editable. Choose **All notes**, **From scale**, both roots **C**, and **+0 octaves**. Explicitly check both scale names in the dialog before pressing **OK once**.
4. Read the resulting pitch numbers in time order in the event list or with [ReaScript `MIDI_GetNote`](https://www.reaper.fm/sdk/reascript/reascripthelp.html#MIDI_GetNote). Compare against the destination row below. Don't infer the dialog settings from the editor's Key Snap display afterwards.
5. Keep the original item. Mapping two different pitches to one loses information; applying the reverse command to that output is not equivalent to Undo. Restore your usual scale file after testing.

| Scale | MIDI pitches in ordinal order, root C |
|---|---|
| 2.1 | `60 61 63 64 66 67 69 70` |
| 2.2 | `60 62 63 65 66 68 69 71` |
| 3.1 | `60 62 63 64 66 67 68 70 71` |
| 3.2 | `60 61 62 64 65 66 68 69 70` |
| 7.1 | `60 61 62 63 65 66 67 68 69 71` |
| 7.2 | `60 61 62 64 65 66 67 68 70 71` |
| 7.5 | `60 61 62 63 64 66 67 68 69 70` |

If you reproduce this on another build, please [report the version, exact scale patterns, dialog settings and input/output MIDI numbers](https://github.com/solyarisoftware/Olivier-Messiaen-Modes/issues). [Next test: repeat schwa’s two D examples](TODO.md) with the same destination and only the source label changed.
