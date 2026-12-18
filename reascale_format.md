# Messiaen modes in REAPER: `.reascale` and `ix_scales`

## Which file should I use?

**Composing in the piano roll? Use `.reascale`.** Suppose you're writing a melody in Messiaen's Mode 2.1. Load [Olivier-Messiaen-Modes.reascale](Olivier-Messiaen-Modes.reascale) in the MIDI Editor, choose C and 2.1, then enable **Key Snap**. As you draw or move notes, they snap to pitches in that scale. Key Snap doesn't filter what you play on your MIDI keyboard.

**Improvising on a MIDI keyboard? Use `ix_scales`.** To hear the same mode as you play, put **JS: MIDI Snap To Key** before your instrument. Choose C and the [scale file](ix_scales/) starting with `2.1`. Try **Block** to hear only the keys that belong to the mode, or **Remap** to move out-of-scale notes to nearby notes in the mode.

**Recording a phrase and editing it later?** You can use both. Select the same root and rotation in the effect and the editor. They don't sync automatically. See [recording setup](recording_and_editing.md#which-notes-get-recorded) to choose whether to record your original notes or the filtered performance.

## How the formats compare

The two formats describe the same **allowed notes** in different ways. A `.reascale` entry also assigns labels to those notes. REAPER can use the labels when transposing from one scale to another. An IX file has no equivalent information.

| Feature | `.reascale` | `ix_scales` |
|---|---|---|
| Where to use it | MIDI Editor → Key Snap | [JS: MIDI Snap To Key](https://github.com/IXix/JSFX/blob/master/Effects/MIDI/MIDI_KeySnap.jsfx) → Scale File |
| What it controls | Pitch snapping while editing | Remapping or blocking MIDI events passing through the effect |
| Representation | 12 characters, one per chromatic position | One semitone offset per line |
| Root | First character, normally `1` | First offset, `0` |
| Excluded note | `0` at that position | Offset omitted |
| Degree labels | Yes; labels may repeat | No |
| Organization | Multiple scales, submenus and separators in one file | One `.txt` file per scale |
| This collection | [One file with 22 entries](Olivier-Messiaen-Modes.reascale) | [22 files](ix_scales/) |

**Zero has opposite roles:** in a `.reascale` pattern it excludes a pitch; in an IX file it includes the root. Both formats use semitones relative to the selected root, not absolute MIDI note numbers. C is just the example root below.

For installation and signal routing, see [playing, recording and editing](recording_and_editing.md).

**JS: MIDI Snap To Key** is [included with REAPER](https://forum.cockos.com/showthread.php?t=6632). To find it, open the track's **FX** window, click **Add** and search for `Snap To Key`. The link in the table takes you to the author's source code. You don't need to download it to follow this guide.

## Make your first scale by ear and by eye

Imagine you've found five notes you like on the piano: **C, D, E, G and A**. You want to keep those notes and leave out everything else. That's the C major pentatonic scale. We'll use it as a simple example before trying a Messiaen mode.

### 1. Pick the keys you want to hear

Start on C, just to the left of a pair of black keys. Play the white keys up to the next C, skipping F and B. Now play the five notes in any order. If you like the sound, you're ready to save the scale.

Here are all the keys from C up to, but not including, the next C. **Give every key a column, including the black keys**, even if you don't play them. Mark the ones you want to keep.

| Key | C | C♯ | D | D♯ | E | F | F♯ | G | G♯ | A | A♯ | B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Keep? | ✓ | | ✓ | | ✓ | | | ✓ | | ✓ | | |
| For the MIDI Editor | 1 | 0 | 2 | 0 | 3 | 0 | 0 | 5 | 0 | 6 | 0 | 0 |
| For the JS effect | 0 | | 2 | | 4 | | | 7 | | 9 | | |

### 2. Save it for the MIDI Editor

For this collection, the white keys C D E F G A B carry the labels `1 2 3 4 5 6 7`. A black key takes the label of the white key immediately to its left. Keep the labels of the keys you marked and write `0` for every other key. Notice that G keeps its label `5` even though you skipped F.

Read the **MIDI Editor** row straight across, including the zeros. Copy this line into a plain text editor and save it as `MyScales.reascale`:

```text
0 "Major pentatonic"    102030050600
```

Load that file from the MIDI Editor's scale menu, choose **C** as the root, select **Major pentatonic** and enable **Key Snap**. Try drawing notes in the piano roll. You should have five available pitches in each octave.

### 3. Save the same scale for your MIDI keyboard

This time, count the keys from left to right, starting with **C as zero**. Count every white and black key, but write down only the numbers of the keys you marked. For instance, C is `0`, C♯ is `1` and D is `2`. You skip C♯ when you play, not when you count.

Copy the nonblank entries from the **JS effect** row into a new plain text file called `My Major Pentatonic.txt`, one number per line. End the file right after `9`.

```text
0
2
4
7
9
```

Save it in [REAPER's `Data/ix_scales` folder](ix_scales/README.md), then add **JS: MIDI Snap To Key** before your instrument. Select your new file, set **Root Note** to **C** and choose **Block**. Play C, C♯, D. You should hear C and D, with silence on C♯.

### 4. Make it your own

Try adding **F**. In the MIDI Editor pattern, change the sixth character from `0` to `4`. In the IX file, insert `5` on its own line between `4` and `7`. Nothing else moves. The two numbers differ because **F is the fourth white key from C, but five semitone steps away**.

To play the same pattern starting on a different note, just change the root in the editor or the effect. You don't need a new file for every key.

## Worked example: Mode 6.4

### 1. Rotate the intervals

Mode 6 repeats the group `2 2 1 1` twice. The suffix `.4` means the fourth position, or three left rotations from `.1`:

```text
6.1    2 2 1 1 2 2 1 1
6.2    2 1 1 2 2 1 1 2
6.3    1 1 2 2 1 1 2 2
6.4    1 2 2 1 1 2 2 1
```

### 2. Add up the intervals to get the IX file

Start at zero. Add each interval to the previous offset. The final step reaches 12, the root of the next octave, so do not store it again.

| | Root | +1 | +2 | +2 | +1 | +1 | +2 | +2 | +1 |
|---|---|---|---|---|---|---|---|---|---|
| Offset | 0 | 1 | 3 | 5 | 6 | 7 | 9 | 11 | 12 |
| Note in C | C | C♯ | D♯ | F | F♯ | G | A | B | C |

The **filename** contains the intervals. The **contents** of `ix_scales/6.4 - 1  2  2  1  1  2  2  1.txt` are the offsets:

```text
0
1
3
5
6
7
9
11
```

Use one integer per line. Following the stock IX examples, this collection ends each file immediately after the final number, with no extra line.

### 3. Place those offsets on the `.reascale` grid

Use one position per semitone. Keep the label at each included position and put `0` everywhere else.

| Offset | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Note in C | C | C♯ | D | D♯ | E | F | F♯ | G | G♯ | A | A♯ | B |
| Sharp-based labels | 1 | 1 | 2 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 |
| Mode 6.4 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 5 | 0 | 6 | 0 | 7 |

Read the bottom row from left to right:

```text
0 "6.4 - 1  2  2  1  1  2  2  1"    110204450607
```

The first `0` **outside** the quotation marks is the entry type, not a note. The quoted name is for the menu. REAPER reads the final pattern, not the intervals in the name. To convert back to IX, list the zero-based positions of all nonzero characters. This recovers the pitches but loses the labels.

## `.reascale` syntax

REAPER ships `Data/sample.reascale` with examples and a format description. Lines beginning with `#` are comments. The first number on each data line has the following meaning:

| Type | Meaning |
|---:|---|
| `-2` | End of submenu |
| `-1` | Separator |
| `0` | Scale |
| `1` | Chord |
| `2` | Start a submenu in the scale section |
| `3` | Start a submenu in the chord section |

For example, the complete Mode 2 submenu is:

```text
2 "Messiaen Mode 2"
0 "2.1 - 1  2  1  2  1  2  1  2"    110230450660
-1
0 "2.2 - 2  1  2  1  2  1  2  1"    102204405607
-2
```

## Degree numbering: Key Snap vs. Transpose

For **Key Snap**, only the positions of nonzero characters matter. For **Transpose between scales**, REAPER also uses the labels to match notes between the source and destination. Labels can repeat. For values above 9, use one character per position: `A` = 10, `B` = 11, `C` = 12. These characters do not create extra pitches between semitones.

This collection uses the sharp-based template `112234455667`. In the C example, C and C♯ share label `1`, D and D♯ share `2`, and so on. This is a **project convention**, not a requirement or a command to display accidentals in a particular way.

For example, REAPER's `sample.reascale` uses `102030506070` for Whole Tone; Mode 1.1 here uses `102030405060`. Both include offsets `0 2 4 6 8 10`.

Another option is to number each included note in ascending order. Compare Mode 2.1:

| Convention | C | C♯ | D♯ | E | F♯ | G | A | A♯ | Pattern |
|---|---|---|---|---|---|---|---|---|---|
| Sharp-based (this collection) | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 6 | `110230450660` |
| Sequential (test only) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | `120340560780` |

Both rows snap to the same eight notes. Sequential labels give each note a unique partner in another sequentially numbered eight-note scale. That does **not** guarantee that REAPER moves every note to its partner.

## Try it in REAPER: Mode 2.1 → 2.2

The [test file](examples/transpose-mode-2.reascale) contains two pairs of scales. It is separate from the main collection. In REAPER 7.86 the sequential pair preserved all eight positions, but that approach did not preserve all nine in Mode 3. See the [measured results and musical examples](transpose_experiments.md).

1. In a scratch project, load the test file in the MIDI Editor. Keep both roots at **C**. Disable any MIDI processing effects and turn off Key Snap while preparing the input.
2. Enter eight successive notes with MIDI numbers `60 61 63 64 66 67 69 70` (C, C♯, D♯, E, F♯, G, A, A♯). Make an independent, unpooled copy before transposing.
3. Select all eight notes in the first item. In **Transpose**, choose the option to transpose from one scale to another. Set the source to **A1** and the destination to **A2**. Record the resulting MIDI numbers in time order.
4. Repeat on the unchanged copy with **B1 → B2**, keeping all other settings identical. Do not transpose the result of the first pass.
5. Compare both outputs with `60 62 63 65 66 68 69 71`. This is the **reference for preserving ordinal position** in 2.2, not a prediction of REAPER's handling of repeated labels. Check for merged pitches, unchanged common notes and octave changes. Note the REAPER version and restore your usual scale file afterwards.

## Sources and verification

- REAPER distribution: `Data/sample.reascale` (syntax and labels), `Data/ix_scales/Major.txt` (offset example) and `Effects/IX/MIDI_KeySnap` (file reader and root-relative comparison).
- [Cockos forum: schwa on how Transpose uses labels](https://forum.cockos.com/showthread.php?t=90613), posts 2 and 4.
- [Cockos forum: IXix on the scale directory and refreshing the file list](https://forum.cockos.com/showthread.php?t=285056).
- [REAPER ReaScript API: MIDI_GetScale](https://www.reaper.fm/sdk/reascript/reascripthelp.html#MIDI_GetScale) reports the root and active pitch mask, not the original degree labels.

Run `python3 validate_scales.py` to check the main collection against the seven repeating interval groups. The validator checks the current labels separately from the allowed pitches. It does not simulate REAPER's Transpose algorithm.
