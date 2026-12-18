# Messiaen modes for JS: MIDI Snap To Key

Each `.txt` file defines one rotation. For example, `6.4` means Mode 6, third left rotation. The numbers in the **filename** are consecutive intervals; the numbers **inside the file** are semitones from the root.

1. In REAPER, choose **Options → Show REAPER resource path in explorer/finder**.
2. Open `Data/ix_scales` in that resource folder. Copy just the 22 `.txt` files here into it, not this README. Back up any existing files with the same names first.
3. Add a new instance of **JS: MIDI Snap To Key** before the instrument. Choose **Root Note**, **Scale File** and **Mode** (`Remap` or `Block`). Set the input channel and note range to match your controller.

Try `Block` with C and preset `6.4`. These are the keys that pass unchanged:

```text
C   C♯   D♯   F   F♯   G   A   B
```

The MIDI Editor uses a [separate .reascale file](../Olivier-Messiaen-Modes.reascale). See [format comparison](../reascale_format.md) and [recording setup](../recording_and_editing.md).
