# Is a rotation a mode?

[Guide](../README.md) · [Rotation and transposition](rotations_and_transpositions.md)

The original design of this collection grew out of Giorgio Robino’s analogy with the seven diatonic modes. Start on each degree, write down the successive intervals and keep one preset for each distinct pattern. The procedure works. What changes with Messiaen is how soon a pattern repeats, and what the word *mode* counts.

## Two ways of comparing diatonic modes

In modern scale teaching, **relative** modes share a collection but have different reference notes. **Parallel** modes share a reference note but use different collections. Read down the second column, then the last.

| Pattern | Relative: white keys from… | Steps in semitones | Parallel: notes from C |
|---|---|---|---|
| Ionian | C | `2 2 1 2 2 2 1` | C D E F G A B |
| Dorian | D | `2 1 2 2 2 1 2` | C D E♭ F G A B♭ |
| Phrygian | E | `1 2 2 2 1 2 2` | C D♭ E♭ F G A♭ B♭ |
| Lydian | F | `2 2 2 1 2 2 1` | C D E F♯ G A B |
| Mixolydian | G | `2 2 1 2 2 1 2` | C D E F G A B♭ |
| Aeolian | A | `2 1 2 2 1 2 2` | C D E♭ F G A♭ B♭ |
| Locrian | B | `1 2 2 1 2 2 2` | C D♭ E♭ F G♭ A♭ B♭ |

C Ionian and D Dorian use the same seven keys. C Dorian instead uses the notes of B♭ major. The interval pattern tells you where the steps lie relative to a chosen note. It cannot tell you whether the music actually establishes that note as a centre. Playing a C major tune from its first D does not by itself make it Dorian.

## Where the analogy changes

Read each collection from each of its notes. The identifiers below label **interval patterns**, not additional modes in Messiaen’s catalogue.

```text
White keys       C    D    E    F    G    A    B
Pattern          1    2    3    4    5    6    7

Mode 2, I        C    D♭   E♭   E    F♯   G    A    B♭
Preset           2.1  2.2  2.1  2.2  2.1  2.2  2.1  2.2

Mode 1, I        C    D    E    F♯   A♭   B♭
Preset           1.1  1.1  1.1  1.1  1.1  1.1
```

In Mode 2, move from C to D♭ and the first step changes from a half step to a whole step. Move on to E♭ and the first pattern is already back. **The pattern has returned before the starting note has.** In Mode 1 it never changes at all.

| Comparison | Diatonic example | Mode 2 analogy |
|---|---|---|
| Keep the collection | C Ionian → D Dorian | `C / 2.1` → `D♭ / 2.2` |
| Keep the reference | C Ionian → C Dorian | `C / 2.1` → `C / 2.2` |
| Move everything up a semitone | C Ionian → D♭ Ionian | `C / 2.1` → `D♭ / 2.1` |

These are comparisons of operations, not terminology borrowed from Messiaen. For his treatment of starting degrees, see [examples 316–317](../research/messiaen_reading_guide.md). A rotation is the act of moving the starting point. The result is a pattern; whether a musical tradition gives that pattern a separate modal identity is another question.

## Keyboard experiment: change the bass, not the menu

Keep `C / 2.1` selected. Play one major triad per bar, then repeat with the same melody over a sustained C. Finally, let F♯ last longer than the other bass notes.

```text
| C   | E♭  | F♯  | A   |
| C   | A   | E♭  | F♯  |
```

All four triads fit the first transposition. Their roots are exactly the four starting notes labelled `2.1` above. From the other four, even the perfect fifth is missing. This is a calculation about available notes. Which chord sounds stable depends on what you play and how you phrase it.

Messiaen discusses these four major tonalities in Chapter XVII, examples 358–359. The progression here is our exercise, not his score.

Next: [Why seven modes yield 22 presets](mathematical_foundations.md)
