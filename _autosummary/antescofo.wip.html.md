# antescofo.wip

WIP (Work In Progress) - Python-native Antescofo alternative.

This package provides a lightweight, Python-only implementation for testing
and experimentation without requiring Max/MSP, PureData, or external Antescofo.

Use this for:

- Development and testing
- Simple playback scenarios
- Apple Silicon compatibility
- Learning and experimentation

Use the main antescofo package (client.py) for:

- Connecting to real Antescofo instances
- Score following (live musician tracking)
- Production performances

Basic usage:

```pycon
>>> from antescofo.wip import PlayableScoreBuilder, SimpleScorePlayer
>>>
>>> # Build a score
>>> score = (
...     PlayableScoreBuilder()
...     .comment("Simple melody")
...     .event("NOTE", 1.0, "C4 60")
...     .event("NOTE", 1.0, "D4 62")
...     .event("NOTE", 1.0, "E4 64")
... )
>>>
>>> # Play it (prints events by default)
>>> player = SimpleScorePlayer(score, tempo=120)
>>> # player.play()  # Uncomment to play
```

Audio playback:

```pycon
>>> from antescofo.wip import play_with_audio, play_with_midi
>>> # play_with_audio(score)  # Requires: pip install sounddevice numpy
>>> # play_with_midi(score)   # Requires: pip install python-rtmidi mido
```

### Functions

| [`play_with_audio`](#antescofo.wip.play_with_audio)(score, \*[, tempo, ...])      | Play score with simple synthesized audio.   |
|------------------------------------------------------------------------------------------------|---------------------------------------------|
| [`play_with_midi`](#antescofo.wip.play_with_midi)(score, \*[, tempo, port_name]) | Play score using MIDI output.               |
| [`create_custom_player`](#antescofo.wip.create_custom_player)(score, \*[, tempo, ...]) | Create a player with custom callbacks.      |

### Classes

| [`Event`](#antescofo.wip.Event)(type, duration, data[, actions])     | A musical event in a score.                                   |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| [`SimpleScorePlayer`](#antescofo.wip.SimpleScorePlayer)(score, \*[, tempo, ...]) | Play Antescofo-style scores using Python callbacks.           |
| [`PlayableScoreBuilder`](#antescofo.wip.PlayableScoreBuilder)()                     | Build Antescofo scores that can be played directly in Python. |

### *class* antescofo.wip.Event(type, duration, data, actions=list())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A musical event in a score.

Represents a single event (note, chord, etc.) with associated actions.

#### type

Event type (e.g., “NOTE”, “CHORD”)

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### duration

Duration in beats

* **Type:**
  [`float`](https://docs.python.org/3/builtins/functions.html#float)

#### data

Event-specific data (e.g., “C4 60” for MIDI note)

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### actions

List of actions to execute when event triggers

* **Type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

### Example

```pycon
>>> event = Event("NOTE", 1.0, "C4 60", ['print "Hello"'])
>>> event.type
'NOTE'
>>> event.duration
1.0
```

### *class* antescofo.wip.PlayableScoreBuilder

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Build Antescofo scores that can be played directly in Python.

This builder creates both:

1. Antescofo text format (for saving .asco files)
2. Event objects (for SimpleScorePlayer)

Can be used as a drop-in replacement for the original ScoreBuilder
while adding playback capabilities.

### Example

```pycon
>>> builder = (
...     PlayableScoreBuilder()
...     .comment("C Major Scale")
...     .event("NOTE", 1.0, "C4 60")
...     .action('print "C4"')
...     .event("NOTE", 1.0, "D4 62")
... )
>>> events = builder.build()
>>> len(events)
2
>>> str(builder).split('\n')[0]
'; C Major Scale'
```

#### action(code)

Add an action to the last event.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Antescofo action code to execute
* **Return type:**
  [`PlayableScoreBuilder`](antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### build()

Build and return the list of Event objects for playback.

Finalizes the score and returns Event objects ready for SimpleScorePlayer.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`Event`](antescofo.wip.events.html.md#antescofo.wip.events.Event)]
* **Returns:**
  List of Event objects

#### comment(text)

Add a comment line.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text (will be prefixed with ‘;’)
* **Return type:**
  [`PlayableScoreBuilder`](antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### event(event_type, duration, data)

Add an event (note, chord, etc.).

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Type of event (e.g., “NOTE”, “CHORD”)
  * **duration** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Duration in beats
  * **data** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event data (e.g., “C4 60” for MIDI note)
* **Return type:**
  [`PlayableScoreBuilder`](antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### get_text()

Get the Antescofo script text.

Alias for \_\_str_\_() for clarity.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Complete Antescofo script as string

#### raw(line)

Add a raw Antescofo script line.

* **Parameters:**
  **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Raw line to add (variable definitions, functions, etc.)
* **Return type:**
  [`PlayableScoreBuilder`](antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### save(filepath)

Save score to Antescofo text file.

* **Parameters:**
  **filepath** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)) – Path to save the .asco.txt file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* antescofo.wip.SimpleScorePlayer(score, `*`, tempo=120, sound_callback=None, action_callback=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Play Antescofo-style scores using Python callbacks.

This is a lightweight alternative that doesn’t require Max/MSP or PureData.
Focuses on timing and event triggering, delegates sound synthesis to callbacks.

#### score

List of Event objects to play

#### tempo

Playback tempo in beats per minute

#### sound_callback

Function called for each note event

#### action_callback

Function called for each action

### Example

```pycon
>>> from antescofo.wip import Event, SimpleScorePlayer
>>> events = [
...     Event("NOTE", 1.0, "C4 60", ['print "C4"']),
...     Event("NOTE", 1.0, "D4 62", ['print "D4"']),
... ]
>>> player = SimpleScorePlayer(events, tempo=120)
>>> # player.play()  # Would play in real-time
```

#### events()

Yield (timestamp, event) pairs for external scheduling.

Useful for integrating with other timing systems or for non-blocking playback.

* **Yields:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`Event`](antescofo.wip.events.html.md#antescofo.wip.events.Event)] – Tuples of (absolute_time_seconds, event)
* **Return type:**
  [*Iterator*](https://docs.python.org/3/library/typing.html#typing.Iterator)[[*tuple*](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[*float*](https://docs.python.org/3/builtins/functions.html#float), [*Event*](antescofo.wip.events.html.md#antescofo.wip.events.Event)]]

### Example

```pycon
>>> from antescofo.wip import Event, SimpleScorePlayer
>>> events = [Event("NOTE", 1.0, "C4 60")]
>>> player = SimpleScorePlayer(events, tempo=120)
>>> list(player.events())
[(0.0, Event(NOTE, 1.0s, 'C4 60'))]
```

#### play()

Play the score in real-time.

Iterates through events, triggers callbacks, and sleeps for correct duration.
This is a blocking operation that runs until the score completes.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### set_tempo(tempo)

Change the playback tempo.

* **Parameters:**
  **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – New tempo in beats per minute
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### antescofo.wip.create_custom_player(score, `*`, tempo=120, on_note=None, on_action=None)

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

### antescofo.wip.play_with_audio(score, `*`, tempo=120, sample_rate=44100, volume=0.3)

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

### antescofo.wip.play_with_midi(score, `*`, tempo=120, port_name=None)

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

### Modules

| [`audio`](antescofo.wip.audio.html.md#module-antescofo.wip.audio)     | Audio playback backends for SimpleScorePlayer.                         |
|---------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| [`builder`](antescofo.wip.builder.html.md#module-antescofo.wip.builder) | Score builder for creating playable scores.                            |
| [`events`](antescofo.wip.events.html.md#module-antescofo.wip.events)   | Event representation for score playback.                               |
| [`player`](antescofo.wip.player.html.md#module-antescofo.wip.player)   | Simple score player - Python-native alternative to Antescofo playback. |
