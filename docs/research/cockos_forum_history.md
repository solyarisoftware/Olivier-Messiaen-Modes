# From a question about chords to a REAPER scale collection

[Guide](../README.md) · [Current scale files](../../README.md#quick-start)

Giorgio Robino posts as **solyarisoftware** on the Cockos forum. The project began with a practical question: how can a musician write chord progressions using Messiaen’s modes in REAPER? The discussion eventually exposed a second question: what should one entry in a scale menu represent?

The links below point to individual posts. The descriptions summarise the exchanges, not the current behaviour of third-party tools.

## 2024: editing, playing and hearing the difference

The [original REAPER thread](https://forum.cockos.com/showthread.php?t=291549) began on 27 May. Its title spells the composer’s name “Messien”, which can make it hard to find by search.

| Date | Milestone |
|---|---|
| 27–30 May | [The opening question](https://forum.cockos.com/showthread.php?p=2785408#post2785408) concerns chords. A [related discussion of scale naming](https://forum.cockos.com/showthread.php?p=2786104#post2786104) turns to the `.reascale` format. |
| 7–8 September | [The repository announcement, #15](https://forum.cockos.com/showthread.php?p=2807260#post2807260) invites testing. [Piano roll readability](https://forum.cockos.com/showthread.php?p=2807410#post2807410) raises the question of seeing the permitted notes. |
| 14–15 September | [Key Snap when recording](https://forum.cockos.com/showthread.php?p=2808762#post2808762) and the [follow-up](https://forum.cockos.com/showthread.php?p=2808897#post2808897) distinguish editing from filtering live MIDI input. |
| 29–30 September | [#16](https://forum.cockos.com/showthread.php?p=2811846#post2811846) considers uses beyond REAPER. [#18](https://forum.cockos.com/showthread.php?p=2811962#post2811962) follows a ReaControlMIDI test. |

The practical distinction survives in the [recording guide](../../recording_and_editing.md): the scale file describes a set of keys, while the tool decides what happens to an incoming or edited note.

## 2024–2025: which scales should ChordGun include?

Most of this exchange with Touristkiller took place in [Pandabot’s original ChordGun thread](https://forum.cockos.com/showthread.php?t=213180), especially [page 10](https://forum.cockos.com/showthread.php?t=213180&page=10) and [page 11](https://forum.cockos.com/showthread.php?t=213180&page=11), not in the later dedicated TK ChordGun thread.

- **Importing custom scales.** [#312](https://forum.cockos.com/showthread.php?p=2806303#post2806303) in September 2024 raised the idea of using `.reascale` files for harmonisation. In October 2025, a [separate loading question](https://forum.cockos.com/showthread.php?p=2899132#post2899132) revisited documentation and transposition. See [#363](https://forum.cockos.com/showthread.php?p=2904081#post2904081) and [#365](https://forum.cockos.com/showthread.php?p=2904091#post2904091) for the import request and implementation constraints.
- **Choosing menu entries.** [#367](https://forum.cockos.com/showthread.php?p=2904111#post2904111), [#369](https://forum.cockos.com/showthread.php?p=2904128#post2904128) and [#370](https://forum.cockos.com/showthread.php?p=2904168#post2904168) discuss an initial eight-entry test. [#372](https://forum.cockos.com/showthread.php?p=2904198#post2904198) and [#374](https://forum.cockos.com/showthread.php?p=2904221#post2904221) cover menu organisation and the 32 entries reported for v2.0.0.
- **Visualising symmetry.** [#375](https://forum.cockos.com/showthread.php?p=2904311#post2904311) and [#386](https://forum.cockos.com/showthread.php?p=2904554#post2904554) explain the repository’s 22 choices. [#391](https://forum.cockos.com/showthread.php?p=2904797#post2904797) proposes a chromatic circle; [#400](https://forum.cockos.com/showthread.php?p=2904892#post2904892) announces a chromatic view.
- **Comparing counts.** Read [#394](https://forum.cockos.com/showthread.php?p=2904846#post2904846), [#395](https://forum.cockos.com/showthread.php?p=2904853#post2904853), [#397](https://forum.cockos.com/showthread.php?p=2904868#post2904868) and [#399](https://forum.cockos.com/showthread.php?p=2904886#post2904886) together for the practical argument, the whole-tone counterexample and the octatonic distinction.
- **Testing the file.** [#413](https://forum.cockos.com/showthread.php?p=2904969#post2904969) reports loading the repository’s `.reascale` in v2.1.6. [#417](https://forum.cockos.com/showthread.php?p=2905032#post2905032) is Giorgio’s reply on 21 November 2025. In the dedicated thread, [Sid’s question](https://forum.cockos.com/showthread.php?p=2905516#post2905516) and [Touristkiller’s answer](https://forum.cockos.com/showthread.php?p=2905616#post2905616) discuss built-in scales, import and editor synchronisation.

## What 22, 32 and 33 count

**32** was a reported menu size in a particular release. It is not a count from the treatise or a claim about today’s software. **22** counts distinct interval patterns in this project. **33** counts distinct pitch collections across the seven modes when the root can vary.

Try the smallest counterexample. The whole-tone scale has only one possible step pattern: every step is two semitones. Yet C and D♭ select different whole-tone collections. A menu with one pattern and a separate root selector already reaches both. Mode 2 similarly needs only two patterns to offer every collection containing a chosen note, even though it has three transpositions overall.

This interpretation is the project’s retrospective analysis. For the derivation, see [Mathematical foundations](../theory/mathematical_foundations.md); for Messiaen’s own distinction, start with [examples 312–317](messiaen_reading_guide.md).
