# antescofo.wip.audio

Audio playback backends for SimpleScorePlayer.

This module provides various audio output options:

- MIDI output
- Synthesized audio (sine waves)
- External synthesis hooks

Each function creates a SimpleScorePlayer configured with the appropriate callbacks.

### Functions

| [`create_custom_player`](#antescofo.wip.audio.create_custom_player)(score, \*[, tempo, ...])   | Create a player with custom callbacks.    |
|--------------------------------------------------------------------------------------------------|-------------------------------------------|
| [`play_with_audio`](#antescofo.wip.audio.play_with_audio)(score, \*[, tempo, ...])        | Play score with simple synthesized audio. |
| [`play_with_midi`](#antescofo.wip.audio.play_with_midi)(score, \*[, tempo, port_name])   | Play score using MIDI output.             |

### antescofo.wip.audio.create_custom_player(score, `*`, tempo=120, on_note=None, on_action=None)

Create a player with custom callbacks.

Use this to integrate with your own synthesis or control systems.

* **Parameters:**
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
  * **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Playback tempo in BPM
  * **on_note** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[`callable`]) – Callback for note events (receives Event object)
  * **on_action** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[`callable`]) – Callback for actions (receives action string)
* **Return type:**
  [`SimpleScorePlayer`](antescofo.wip.player.html.md#antescofo.wip.player.SimpleScorePlayer)
* **Returns:**
  Configured SimpleScorePlayer instance

### Example

```pycon
>>> from antescofo.wip import Event, create_custom_player
>>> def my_synth(event):
...     print(f"Custom synth: {event.data}")
>>> score = [Event("NOTE", 1.0, "C4 60")]
>>> player = create_custom_player(score, on_note=my_synth)
>>> # player.play()  # Would use custom callback
```

### antescofo.wip.audio.play_with_audio(score, `*`, tempo=120, sample_rate=44100, volume=0.3)

Play score with simple synthesized audio.

Uses sine wave synthesis for a basic but functional audio output.
Requires: pip install sounddevice numpy

* **Parameters:**
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
  * **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Playback tempo in BPM
  * **sample_rate** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Audio sample rate in Hz
  * **volume** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Playback volume (0.0 to 1.0)
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### Example

```pycon
>>> from antescofo.wip import Event, play_with_audio
>>> score = [Event("NOTE", 1.0, "C4 60")]
>>> # play_with_audio(score)  # Would play synthesized audio
```

### antescofo.wip.audio.play_with_midi(score, `*`, tempo=120, port_name=None)

Play score using MIDI output.

Requires: pip install python-rtmidi mido

* **Parameters:**
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
  * **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Playback tempo in BPM
  * **port_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Name of MIDI port to use (None for default)
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### Example

```pycon
>>> from antescofo.wip import Event, play_with_midi
>>> score = [Event("NOTE", 1.0, "C4 60")]
>>> # play_with_midi(score)  # Would play via MIDI
```
