# Olivier Messiaen Modes

Play and edit Olivier Messiaen's seven modes of limited transposition in [REAPER](https://www.reaper.fm/). Both formats below contain the same **22 distinct rotations**. You only need the files for the tool you use.

## Start here: editing or playing live?

A **`.reascale`** file puts the whole collection in one menu. The **`ix_scales`** folder holds separate text files for the MIDI effect that can silence out-of-scale keys. The file defines the allowed pitches; the tool decides what happens when you play or draw a note outside the scale.

| To… | Use | Files |
|---|---|---|
| Snap notes while editing in the MIDI Editor | Key Snap | [Olivier-Messiaen-Modes.reascale](Olivier-Messiaen-Modes.reascale) |
| Move incoming notes into the scale as you play | ReaControlMIDI → Snap to scale | The same `.reascale` file |
| Silence out-of-scale keys (**Block**) or redirect them to nearby pitches (**Remap**) | JS: MIDI Snap To Key | [ix_scales](ix_scales/) — one `.txt` per rotation |

**Try C and Mode 2.1.** In the piano roll, load the `.reascale` file and enable Key Snap. On a keyboard, put JS: MIDI Snap To Key before your instrument and select the `2.1` text file. Play C♯ and then D: **Block** gives you one attack, **Remap** gives you C♯ twice. The editor does not filter live input or sync its settings with the effect.

[Playing and recording](recording_and_editing.md) · [Make your own scale](reascale_format.md) · [Harp glissandi](harp_glissandi.md) · [Changelog](CHANGELOG.md)

**Updating an older installation?** Replace the `.reascale` file and the `6.4` IX file if you use them. See the [update instructions](CHANGELOG.md#updating-your-reaper-files).

![Messiaen modes in the REAPER MIDI Editor](img/screenshot.png)


## Olivier Messiaen's 7 Modes of Limited Transposition

In *The Technique of My Musical Language*, Olivier Messiaen describes seven scales built from repeating groups of intervals. Their symmetry limits how many different pitch sets you can get by moving the entire scale up or down. Try moving a whole-tone scale up two semitones: you land on the same set of notes.

The descriptions below suggest sounds to explore, not fixed meanings for each mode. For examples from the repertoire, see the [listening guide](usage_and_influences.md).


### Naming Conventions

**Rotation**  
A key feature of each mode is its ability to be "shifted" or rotated, creating new interval patterns while maintaining the essential character of the mode. The number of unique shifts within each mode varies, ranging from 1 to 5.  
For example, consider Mode 2:  
- In this mode, the *root position* has the following sequence of intervals (in semitones): 1 2 1 2 1 2 1 2. I refer to this as *2.1*.  
- Rotate the sequence one place to the left to get the *first rotation*: 2 1 2 1 2 1 2 1. This is *2.2*. The second number counts positions starting at 1, not semitones of transposition.

**Transposition**  
Transposition shifts every pitch by the same number of semitones. The interval sequence stays the same. Because of symmetry, the **set of pitches within the octave** repeats after fewer than 12 shifts. For example, transposing Mode 2 by three semitones gives the original pitch set.

| Mode | Repeating intervals (semitones) | Notes | Distinct rotations | Distinct transpositions |
|---|---|---:|---:|---:|
| 1 | `2` | 6 | 1 | 2 |
| 2 | `1 2` | 8 | 2 | 3 |
| 3 | `2 1 1` | 9 | 3 | 4 |
| 4 | `1 1 3 1` | 8 | 4 | 6 |
| 5 | `1 4 1` | 6 | 3 | 6 |
| 6 | `2 2 1 1` | 8 | 4 | 6 |
| 7 | `1 1 1 2 1` | 10 | 5 | 6 |
| **Total** | | | **22** | **33** |

**Truncation**  
Truncation is a technique for creating new modes by systematically removing notes from an existing mode while preserving its symmetry and limited transposition properties. Modes 3 and 7 are not truncated modes themselves, but serve as parent modes for others:

- Mode 7 contains Modes 1, 2, 4, 5, and 6  
- Mode 3 contains Mode 1  
- Mode 6 contains Modes 1 and 5  
- Mode 4 contains Mode 5  

This hierarchical relationship demonstrates how truncation can generate simpler modes from more complex ones while maintaining the characteristic properties of Messiaen's system.

In the following sections, each mode is presented with its unique identifier (Id), the sequence of intervals in semitones, and the shift or rotation relative to the root position.

### Mode 1
Whole-tone scale. 6 Notes, 1 Rotation, 2 Transpositions.  

The whole-tone scale is used to create a sense of ambiguity, dreaminess, and suspension of traditional tonality. 
It evokes a floating, ethereal atmosphere, often associated with the mystical or otherworldly. In Messiaen's work, it can represent transcendence, timelessness, or the dissolution of earthly constraints.

| Id | Intervals in Semitones | Rotation |
|:--------|:-----------------------|---------------|
| 1.1     | `2 2 2 2 2 2`          | Root (unique) position |

### Mode 2
Octatonic, diminished, whole-half, or half-whole scale. 8 Notes, 2 Rotations, 3 Transpositions.  

Versatile mode creating tension, dissonance, and unease, but also capable of expressing divine love and joy. Evokes feelings of emptiness, desolation, or the supernatural. Can create an atmosphere of mystery or foreboding. Often used to represent conflict, both spiritual and earthly. Its symmetrical structure allows for complex harmonic possibilities, contributing to its wide range of expressive potential.

| Id | Intervals in Semitones | Rotation |
|:--------|:-----------------------|:---------------|
| 2.1     | `1 2 1 2 1 2 1 2`      | Root position  |  
| 2.2     | `2 1 2 1 2 1 2 1`      | First Rotation (left)    |

### Mode 3
Contains tones and semitones. 9 Notes, 3 Rotations, 4 Transpositions.  

Primarily associated with joy, vibrancy, and exuberance. Evokes the sounds of nature, particularly birdsong, which was a significant influence on Messiaen. Creates an atmosphere of celebration, life, and renewal. Also linked to charm and voluptuousness in Messiaen's writings, suggesting a sensual or hedonistic quality. Can represent divine joy or ecstatic religious experiences.

| Id | Intervals in Semitones | Rotation |
|:--------|:-----------------------|:---------------------|
| 3.1     | `2 1 1 2 1 1 2 1 1`    | Root position        | 
| 3.2     | `1 1 2 1 1 2 1 1 2`    | First Rotation (left)   |
| 3.3     | `1 2 1 1 2 1 1 2 1`    | Second Rotation (left)  | 

### Mode 4
Contains semitones and minor thirds. 8 Notes, 4 Rotations, 6 Transpositions.  

Creates a sense of majesty, power, and grandeur. Evokes feelings of awe, reverence, or the sublime. Often used to represent divine authority or cosmic forces. Can create an atmosphere of expansiveness or infinity, suitable for depicting vast celestial spaces or profound spiritual concepts. Its intervals can suggest both stability and tension, allowing for complex emotional expressions.

| Id | Intervals in Semitones | Rotation |
|:--------|:-----------------------|:---------------|
| 4.1     | `1 1 3 1 1 1 3 1`      | Root position              | 
| 4.2     | `1 3 1 1 1 3 1 1`      | First Rotation (left)               | 
| 4.3     | `3 1 1 1 3 1 1 1`      | Second Rotation (left)               |
| 4.4     | `1 1 1 3 1 1 1 3`      | Third Rotation (left)               |

### Mode 5
Contains semitones and major thirds. 6 Notes, 3 Rotations, 6 Transpositions.  

Typically used to evoke brightness, radiance, and brilliance. Creates an atmosphere of light, illumination, or divine presence. Often associated with celestial or heavenly imagery. Can represent enlightenment, revelation, or spiritual awakening. Its structure allows for shimmering, colorful harmonies that can evoke a sense of wonder or transcendence.

| Id | Intervals in Semitones | Rotations |
|:--------|:-----------------------|:---------------|
| 5.1     | `1 4 1 1 4 1`          | Root position              | 
| 5.2     | `4 1 1 4 1 1`          | First Rotation (left)               | 
| 5.3     | `1 1 4 1 1 4`          | Second Rotation (left)               | 

### Mode 6
Contains tones and semitones. 8 notes, 4 Rotations, 6 Transpositions.  

Associated with complex emotional states. Can create serenity and tranquility, but also used to express love and tenderness. Evokes a contemplative atmosphere, suitable for moments of deep reflection or prayer. Its harmonic possibilities allow for both gentle, soothing passages and more intense expressions of devotion or spiritual longing. Often used in slower, more introspective movements.
 
| Id | Intervals in Semitones | Rotation  | 
|:--------|:-----------------------|:--------------------|
| 6.1     | `2 2 1 1 2 2 1 1`      | Root position       |
| 6.2     | `2 1 1 2 2 1 1 2`      | First Rotation (left)  |
| 6.3     | `1 1 2 2 1 1 2 2`      | Second Rotation (left) |
| 6.4     | `1 2 2 1 1 2 2 1`      | Third Rotation (left)  |

### Mode 7
Contains semitones and tones. Most complex pattern. 10 Notes, 5 Rotations, 6 Transpositions.  
Creates intensity and drama, often associated with a combination of grief and joy, or what Messiaen called "mystical love". Evokes struggle, passion, or transformation. Can create an atmosphere of spiritual crisis or ecstasy. Its complex structure allows for highly expressive harmonies, capable of representing the turbulent emotions of religious experience or the mystery of divine love. Often used in climactic or pivotal moments in Messiaen's works.

| Id | Intervals in Semitones | Rotation |
|:--------|:-----------------------|:--------------------|
| 7.1     | `1 1 1 2 1 1 1 1 2 1`  | Root position       |
| 7.2     | `1 1 2 1 1 1 1 2 1 1`  | First Rotation (left)  |
| 7.3     | `1 2 1 1 1 1 2 1 1 1`  | Second Rotation (left) |
| 7.4     | `2 1 1 1 1 2 1 1 1 1`  | Third Rotation (left)  |
| 7.5     | `1 1 1 1 2 1 1 1 1 2`  | Fourth Rotation (left) |

### Modes of limited transposition: quick reference

| Mode | Id   | Intervals in Semitones  | Rotation                    |
|:-----|:-----|:------------------------|:----------------------------|
| 1    | 1.1  | `2 2 2 2 2 2`           | Root (unique) position       |
| 2    | 2.1  | `1 2 1 2 1 2 1 2`       | Root position                |
| 2    | 2.2  | `2 1 2 1 2 1 2 1`       | First Rotation (left)        |
| 3    | 3.1  | `2 1 1 2 1 1 2 1 1`     | Root position                |
| 3    | 3.2  | `1 1 2 1 1 2 1 1 2`     | First Rotation (left)        |
| 3    | 3.3  | `1 2 1 1 2 1 1 2 1`     | Second Rotation (left)       |
| 4    | 4.1  | `1 1 3 1 1 1 3 1`       | Root position                |
| 4    | 4.2  | `1 3 1 1 1 3 1 1`       | First Rotation (left)        |
| 4    | 4.3  | `3 1 1 1 3 1 1 1`       | Second Rotation (left)       |
| 4    | 4.4  | `1 1 1 3 1 1 1 3`       | Third Rotation (left)        |
| 5    | 5.1  | `1 4 1 1 4 1`           | Root position                |
| 5    | 5.2  | `4 1 1 4 1 1`           | First Rotation (left)        |
| 5    | 5.3  | `1 1 4 1 1 4`           | Second Rotation (left)       |
| 6    | 6.1  | `2 2 1 1 2 2 1 1`       | Root position                |
| 6    | 6.2  | `2 1 1 2 2 1 1 2`       | First Rotation (left)        |
| 6    | 6.3  | `1 1 2 2 1 1 2 2`       | Second Rotation (left)       |
| 6    | 6.4  | `1 2 2 1 1 2 2 1`       | Third Rotation (left)        |
| 7    | 7.1  | `1 1 1 2 1 1 1 1 2 1`   | Root position                |
| 7    | 7.2  | `1 1 2 1 1 1 1 2 1 1`   | First Rotation (left)        |
| 7    | 7.3  | `1 2 1 1 1 1 2 1 1 1`   | Second Rotation (left)       |
| 7    | 7.4  | `2 1 1 1 1 2 1 1 1 1`   | Third Rotation (left)        |
| 7    | 7.5  | `1 1 1 1 2 1 1 1 1 2`   | Fourth Rotation (left)       |


## Validate the scale files

Run `python3 validate_scales.py` from the repository root (Python 3.8+, no dependencies). The script derives each rotation from its repeating intervals and checks both files against the expected notes, not just against each other. It also checks the menu structure, labels, IX filenames and the current [degree numbering convention](reascale_format.md). It does not launch REAPER or test its Transpose command.

## Related guides
- [Harp glissandi in Messiaen’s modes](harp_glissandi.md) — Which modes fit a single pedal setting? Try three MIDI examples and compare a harp glissando with a full octatonic run.

- [Recording and editing](recording_and_editing.md) — Choose between Input FX and Track FX.
- [Scale formats](reascale_format.md) — Build a scale by hand and compare two ways to label degrees.
- [Transpose experiments](transpose_experiments.md) — Why did two different nine-note runs produce the same six pitches in REAPER? Compare the MIDI results and try the test files.
- [Chords in modes](chords_in_modes.md) — Explore chord suggestions from Lokasenna’s Theory Helper and check them against the scale.
- [Chord formulas](chords.md) and [interval tables](intervals_table.md) — Translate between degrees and semitones.
- [Listening guide](usage_and_influences.md) — Compare whole-tone and octatonic passages and explore further listening.


## References

- [The Technique of My Musical Language (translated in English)](https://monoskop.org/images/5/50/Messiaen_Olivier_The_Technique_of_My_Musical_Language.pdf)
- [wikipedia page](https://en.wikipedia.org/wiki/Mode_of_limited_transposition)
- [Related Reaper Forum Thread](https://forum.cockos.com/showthread.php?p=2807156#post2807156)
- Rick Beato's introductory youtube video:  
  [![Rick Beato's introductory youtube video](https://img.youtube.com/vi/nCXxV7eDEPc/0.jpg)](https://www.youtube.com/watch?v=nCXxV7eDEPc)


## 🙏 Status / How to contribute

The scale files are checked against the interval patterns. The chord collection and the comparison of Transpose behaviour are works in progress.

Contributions and suggestions are welcome. Please [open an issue](https://github.com/solyarisoftware/Olivier-Messiaen-Modes/issues) with your REAPER version, root, rotation and the notes you expected to hear.
You can also contact me via email (giorgio.robino@gmail.com).

**IF YOU LIKE THE PROJECT, PLEASE ⭐️STAR THIS REPOSITORY TO SHOW YOUR SUPPORT!**

## License

[MIT](LICENSE) — Copyright (c) 2024 Giorgio Robino.

Use it, change it, ship it; just keep the copyright notice. The `.reascale` file and the
documents here are meant to be reused.

[Back to top](#olivier-messiaen-modes)

---
