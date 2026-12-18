# Playing, recording and editing in REAPER

**Should an out-of-scale key stay silent or play a different note?** Choose **BLOCK** for silence (no new attack) or **REMAP** to hear a nearby note in the scale. In C Mode 2.1, play C♯ and then D. With **JS: MIDI Snap To Key**, Block gives you one C♯ and no second attack. Remap gives you C♯ twice.

## Which tool should I use?

| Tool | Scale file | What it can do | What it can't do |
|---|---|---|---|
| MIDI Editor → **Key Snap** | `.reascale` | Constrain pitches as you draw or move notes | Block or remap incoming keyboard notes in real time; changing the scale alone doesn't rewrite an existing take |
| **ReaControlMIDI** → Snap to scale | `.reascale` | Remap notes to the scale as you play or during playback | Its Snap to scale control has no documented Block option |
| **JS: MIDI Snap To Key** → Mode | `ix_scales` (`.txt`) | **Block** or **Remap** notes on the selected channel and within the selected range | Read `.reascale` files or automatically follow the MIDI Editor's scale |

For live playing, put **one** MIDI effect before the instrument. You can still use Key Snap for editing. Select the same root and rotation in both places if you want them to agree. To record only the notes you hear, see [Input FX vs. Track FX](#which-notes-get-recorded).

## Editing in the MIDI Editor

1. Open a MIDI item in the MIDI Editor. In the scale menu next to **Key Snap**, choose **Load…** and select [Olivier-Messiaen-Modes.reascale](Olivier-Messiaen-Modes.reascale).
2. Choose a root and a rotation, for example **C → Messiaen Mode 1 → 1.1**. Enable **Key Snap** to constrain pitch edits. Grid snapping controls timing, not pitch.
3. With C and 1.1, the whole-tone scale contains C, D, E, F♯, G♯ and A♯. Changing the scale does not rewrite existing notes. To adjust recorded notes, select them and look for **Force selected notes in key signature** in the MIDI Editor action list.

To change the mode of an **existing phrase**, use **Transpose notes… → From scale / To scale** on an independent copy. Two successive pitches can land on the same note even when both scales have the same number of degrees. See the [Transpose experiments](transpose_experiments.md) for MIDI examples and a step-by-step test.

## Playing through a MIDI effect

Choose **one** of the effects below. Arm the track, enable input monitoring and select the correct MIDI input. A second scale filter can change the output of the first one.

### JS: MIDI Snap To Key

[Install the IX text files](ix_scales/README.md), then add **JS: MIDI Snap To Key** before the instrument. Select root C and the scale file beginning with `1.1` for the whole-tone example. Check the input channel, note range and On/Off switch.

- **Block** suppresses notes outside the scale. Try C, C♯, D: only C and D should sound.
- **Remap** moves out-of-scale notes to allowed pitches.

The effect reads `Data/ix_scales`, not the `.reascale` file. [Compare the two formats](reascale_format.md).

![](img/js_midi_snap_to_key.png)

### Why do two different keys play the same pitch?

The screenshot above shows **Remap**. If you want out-of-scale keys to stay silent, change **Mode** to **Block**. You don't need to edit the scale file.

> [!IMPORTANT]
> Disable any earlier **Snap to scale** effect: once a note has been remapped to an allowed pitch, Block cannot tell which key you pressed.

Try **C → 2.1** (octatonic). Play these keys one at a time, releasing each before the next. The table shows the expected attacks for the bundled [IX effect](https://github.com/IXix/JSFX/blob/master/Effects/MIDI/MIDI_KeySnap.jsfx). A dash means no new note sounds.

| Key pressed | C | C♯ | D | D♯ | E | F | F♯ | G | G♯ | A | A♯ | B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Remap | C | C♯ | C♯ | D♯ | E | E | F♯ | G | G | A | A♯ | A♯ |
| Block | C | C♯ | — | D♯ | E | — | F♯ | G | — | A | A♯ | — |

For example, D is equally close to C♯ and D♯. The IX effect keeps the first match in the ascending file, so D plays C♯ in Remap mode. This is not a rule that every scale or plugin always rounds down. If you still hear D in Block mode, check the input channel, note range and any parallel path to the instrument.

### VST: ReaControlMIDI (Cockos)

Alternatively, add **ReaControlMIDI** before the instrument. In its snapping controls, choose the same root and scale as in the editor, for example C and `1.1` for the whole-tone scale. This option does not require the IX text files.

![](img/screenshot-reacontrolmidi.PNG)

## Which notes get recorded?

With normal MIDI input recording, the placement of the effect determines what goes into the item:

| Goal | Where to put the MIDI effect | Recorded MIDI |
|---|---|---|
| Keep the original performance and change the mode later | Track FX, before the instrument | Original input notes |
| Store the filtered performance | Input FX, with the instrument in Track FX | Remapped notes, or only notes allowed through in Block mode |

Try a short recording and inspect the item in the piano roll. Bypass the track MIDI effect during playback to hear what was actually stored.

## Further reading

- [Harp glissandi in Messiaen’s modes](harp_glissandi.md) — when repeated notes are intentional and why neither Block nor Remap models seven harp strings.

- [Cockos forum: key snapping when recording](https://forum.cockos.com/showthread.php?t=294376)
- [Related Cockos forum discussion](https://forum.cockos.com/showthread.php?p=2808897#post2808897)
- [Kenny Gioia's video walkthrough](https://www.youtube.com/watch?v=dRN5NToxBlw&t=19s)
