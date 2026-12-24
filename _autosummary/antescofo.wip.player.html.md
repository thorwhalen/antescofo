# antescofo.wip.player

Simple score player - Python-native alternative to Antescofo playback.

This module provides a lightweight score playback engine that doesn’t require
Max/MSP, PureData, or external Antescofo installation. It focuses on timing
and event triggering, delegating sound synthesis to callbacks.

### Classes

| [`SimpleScorePlayer`](#antescofo.wip.player.SimpleScorePlayer)(score, \*[, tempo, ...])   | Play Antescofo-style scores using Python callbacks.   |
|-----------------------------------------------------------------------------------------------|-------------------------------------------------------|

### *class* antescofo.wip.player.SimpleScorePlayer(score, `*`, tempo=120, sound_callback=None, action_callback=None)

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
