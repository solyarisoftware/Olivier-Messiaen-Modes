# Harp glissandi in Messiaen’s modes

**For a pedal-harp glissando, write one attack per string, not one per piano key.** For a run, write the notes you want the player to pick out. The difference matters most when two strings sound alike, or when the scale has more notes than the harp has strings in an octave.

Try these two ascending phrases in REAPER with a harp sound. Both stay inside **C Mode 2.1**:

```text
Octatonic run:       C  D♭  E♭  E  F♯  G  A  B♭  C
Harp glissando:      C  D♭      E  F♯  G  A  B♭  C
```

Play the second line **without a pause** where E♭ was. The harpist has set the D string to D♭ and the E string to E. There is no separate E♭ string to cross. The hand simply goes from D♭ to E.

## What the hand plays and what the feet do

On a concert double-action pedal harp, the hand crosses seven strings per octave: **C D E F G A B**. Each pedal sets one letter to flat, natural or sharp across the pedal-controlled octaves. For instance, setting the D pedal to flat gives you D♭ on every connected D string. It doesn't give you a choice between D♭ and D while you play.

The order changes depending on what you're describing:

| View | Order | Use it to… |
|---|---|---|
| Strings, low to high | `C D E F G A B` | Enter the notes of an ascending sweep |
| Pedals, left foot then right foot | `D C B │ E F G A` | Tell a harpist how to prepare the strings |

This guide assumes a **continuous sweep across all adjacent strings**, with the pedals fixed and no strings deliberately muted. It uses the middle register, away from the lowest strings that may need to be tuned by hand. A shorter gesture, a fingered passage or a change of pedals between sweeps gives you other options.

## Why repeated notes can sound right

On a piano, D♯ and E♭ share a key. On a harp, the D string raised to D♯ and the E string lowered to E♭ are **two separate strings**. They can ring together. This is called an *enharmonic unison*.

### A diminished seventh inside Mode 2.1

Try this traditional glissando sound. The four pitches C, E♭, F♯ and A all belong to C Mode 2.1.

```text
Pedals:  D♯ C♮ B♯ │ E♭ F♯ G♭ A♮
```

| String crossed | C | D | E | F | G | A | B | Next C |
|---|---|---|---|---|---|---|---|---|
| String tuning | C | D♯ | E♭ | F♯ | G♭ | A | B♯ | C |
| Sounding MIDI note | 60 | 63 | 63 | 66 | 66 | 69 | 72 | 72 |

The last pair is easy to miss: **B♯ sounds at the next C**, not the C where you started. Keep both attacks when the hand crosses both strings. Reverse the entire sequence for a descending sweep.

These repeats are intentional. They come from the pedal setting, not from asking a plugin to correct a wrong note. A conventional MIDI instrument may retrigger or cut off the first voice when the same note is played again. Listen to the pairs in isolation before adjusting the whole glissando.

## Three settings to try in REAPER

Each row starts on MIDI 60 and ends on the next C. The final C is the first string of the next octave. For a longer sweep, repeat the **first seven** entries 12 semitones higher, then add the final landing note once.

| Sound | Pedals: `D C B │ E F G A` | Ascending MIDI notes | What to listen for |
|---|---|---|---|
| Mode 1.1 — whole tone | `D♮ C♮ B♭ │ E♮ F♭ G♭ A♭` | `60 62 64 64 66 68 70 72` | E and F♭ ring at the same pitch. All six pitches of the mode are present. |
| Mode 2.1 — seven-note subset | `D♭ C♮ B♭ │ E♮ F♯ G♮ A♮` | `60 61 64 66 67 69 70 72` | The wider leap from D♭ to E takes just one string crossing. |
| Mode 2.1 — diminished seventh | `D♯ C♮ B♯ │ E♭ F♯ G♭ A♮` | `60 63 63 66 66 69 72 72` | Three pairs of strings reinforce the same pitches, including the pair across the octave boundary. |

The seven-note setting is one choice, not a rule. If E♭ matters more than E, move the **E pedal to flat** before the sweep. The strings now give C, D♭, E♭, F♯, G, A, B♭. You're still inside Mode 2.1, but the wider leap has moved.

## Which Messiaen modes fit a single sweep?

There are two different questions: **Can every string stay inside the mode?** And **can we hear every pitch of the mode?** A glissando can satisfy the first without satisfying the second.

| Mode | Pitches in the mode | Most distinct pitches in an all-in-mode sweep | Can the sweep cover the whole mode? |
|---|---:|---:|---|
| 1 | 6 | 6 | Yes, with an enharmonic unison |
| 2 | 8 | 7 | No, omit at least one pitch |
| 3 | 9 | 7 | No, omit at least two |
| 4 | 8 | 7 | No, omit at least one |
| 5 | 6 | No valid setting | No, at least one string falls outside the mode |
| 6 | 8 | 7 | No, omit at least one |
| 7 | 10 | 7 | No, omit at least three |

### Why Mode 5 is harder than Mode 1

Both have six pitches. The difference is **where the gaps fall**. Play C Mode 5.1:

```text
C  D♭  F  G♭  G  B
```

Now try to tune the A string. Its three choices are A♭, A and A♯. None belongs to the mode. No adjustment of the other pedals can solve that problem.

For a **fingered run**, try `D♭ C♮ B♮ │ E♯ F♯ G♮ A♮`. Pluck the C, D, E, F, G and B strings, **skipping A**. E♯ supplies F and F♯ supplies G♭. You get all six pitches without moving a pedal. That's a different gesture from brushing every string.

### How the table was checked

Each of the seven pedals has three positions, giving **3⁷ = 2,187 settings**. For each of the 22 rotations and each of the 12 possible roots, we checked every setting. We rejected settings with even one string outside the mode, then counted distinct pitches ignoring octaves and enharmonic spellings. The maxima above held for every root and rotation. The number of possible settings can vary.

These are pitch calculations, not a claim that every transition between settings is comfortable at tempo. If you're writing for a player, show the first octave explicitly and allow time for pedal changes between gestures.

## BLOCK, REMAP or a written-out run?

Start with an evenly spaced **chromatic** sweep in C Mode 2.1. Here is what [JS: MIDI Snap To Key](recording_and_editing.md#why-do-two-different-keys-play-the-same-pitch) does when the keys are played one at a time:

```text
Input:    C   C♯  D   D♯  E   F   F♯  G   G♯  A   A♯  B
BLOCK:    C   C♯  –   D♯  E   –   F♯  G   –   A   A♯  –
REMAP:    C   C♯  C♯  D♯  E   E   F♯  G   G   A   A♯  A♯
```

- **BLOCK** is useful for exploring the mode on a keyboard. It removes attacks but doesn't close the time gaps. With this input you'll hear alternating short and long gaps.
- **REMAP** keeps the pulse here, but the repeated pitches follow the twelve keyboard keys, not seven harp strings.
- **For a smooth octatonic run**, enter `60 61 63 64 66 67 69 70 72` at the spacing you want. This gives the full scale as a MIDI effect, not a fixed-pedal harp glissando.
- **For a pedal-harp glissando**, use a seven-string pattern from the table. Neither plugin mode models the pedals.

### A quick listening test

1. In the piano roll, enter the seven-note Mode 2.1 subset above. Bypass live pitch correction so you hear exactly what you wrote.
2. Put the first C on one beat and the next C on the following beat. Space the seven string crossings evenly between them. At 120 BPM that's about **71 ms** between attacks.
3. Duplicate the phrase and replace its pitches with the diminished-seventh setting. Keep the timing identical. Listen for the change in colour from the paired strings.
4. Try a gentle acceleration towards the landing note. Let different pitches ring over one another if the patch allows it. For repeated MIDI pitches, check how the instrument handles overlapping notes; use separate attacks rather than merging the pair.

For a printed part, keep the string spellings as well as the sounding notes. A MIDI note number alone cannot tell a harpist whether you intended D♯, E♭, or both.

## Further reading

- [Harp Inside Out — Composing for the Harp](https://www.harpinsideout.com/composing-for-the-harp): strings, pedal mechanics, pedal order and notation.
- [Harp Spectrum — Composing for the Harp](https://www.harpspectrum.org/harpworks/composing_for_harp/composing_for_harp.shtml): repeated notes, enharmonics and glissandos.
- [Playing, recording and editing in REAPER](recording_and_editing.md) and [how the scale files work](reascale_format.md).
