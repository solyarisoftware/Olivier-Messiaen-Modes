# Rotation and transposition

[Guide](../README.md) · [REAPER settings for Mode 2](../../README.md#mode-2)

Suppose a score calls for Mode 2, second transposition. Should you choose `C / 2.2`? **No.** Choose `D♭ / 2.1` or `D / 2.2`. To hear why, separate two questions: which keys are available, and from which key are you reading them?

## Messiaen’s examples 312–315: move the entire collection

In [Chapter XVI, §3](../research/messiaen_reading_guide.md), the starting collection already counts as the **first** transposition. Move every pitch up a semitone to reach the next one. This diagram keeps the keyboard fixed. Each `x` marks an available key, in any octave.

```text
Example     C  C♯ D  D♯ E  F  F♯ G  G♯ A  A♯ B
312   I     x  x  .  x  x  .  x  x  .  x  x  .
313   II    .  x  x  .  x  x  .  x  x  .  x  x
314   III   x  .  x  x  .  x  x  .  x  x  .  x
315   IV    x  x  .  x  x  .  x  x  .  x  x  .
```

The fourth row repeats the first. A melody transposed up three semitones still sounds higher, but it uses the same pool of keys. Only rows I and III contain C.

## Examples 316–317: change the starting degree

Read row I from C, then from its next note. The numbers are ascending intervals in semitones, including the step to the octave.

```text
C / 2.1     C   D♭  E♭  E   F♯  G   A   B♭  C
              1   2   1   2   1   2   1   2
D♭ / 2.2    D♭  E♭  E   F♯  G   A   B♭  C   D♭
              2   1   2   1   2   1   2   1
```

In example 316 the order of whole and half steps changes, but the available notes and chords do not. In 317 several voices start on different degrees of this same collection. In REAPER, you can leave `C / 2.1` selected for all the voices. Each can start wherever you write its first note.

## Three experiments from the same starting point

> [!TIP]
> Reset to `C / 2.1` before each experiment. These settings describe allowed notes. Changing the menu alone does not transpose an existing MIDI phrase.

| Action | Equivalent setting | First two steps | Collection |
|---|---|---|---|
| Read from the next degree | `D♭ / 2.2` | 2, 1 | I |
| Keep C and rotate the pattern | `C / 2.2` | 2, 1 | III |
| Transpose the original up one semitone | `D♭ / 2.1` | 1, 2 | II |

**1. Same keys, different attack.** Play the two lines above at the same speed. Then loop the same eight pitches in a fixed register, moving the loop start by one note. Avoid doubling the closing note. Try first with even dynamics, then accent the first beat. Which difference comes from the starting interval and which from the metre?

**2. Same reference, different keys.** To bring the second line back to C, move it down one semitone. Because the collection repeats every three semitones, −1 and +2 give the same keys: transposition III. Compare the two sets by holding a low C and playing the upper voices below.

| Setting | Upper voices | Keys shared by both settings |
|---|---|---|
| `C / 2.1` | E–G–B♭ | C, E♭, F♯, A |
| `C / 2.2` | F–A♭–B | C, E♭, F♯, A |

Each upper voice rises a semitone. Now play only the shared keys: they form a diminished seventh chord, enharmonically. Nothing in that chord alone tells you which collection is active. Try a complete C major or C minor triad next. Both fit I; neither fits III because G is absent.

**3. Same steps, different pitches.** Transpose the entire first line up one semitone, including the starting note. The first interval is still a half step. C no longer belongs to the collection. If you deliberately keep the original bass C, put it on a separate unfiltered track: you are now hearing a pitch outside the new mode against the melody.

## A useful shortcut

To reach every transposition, keep `.1` and move the root chromatically. To keep a particular note available, keep the root and switch presets. To start a phrase on another allowed note, you need to change neither.

Next: [Is a rotation a mode?](diatonic_and_symmetric_modes.md) · [Calculate the transposition for any root](mathematical_foundations.md)
