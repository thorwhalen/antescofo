# antescofo.wip.events

Event representation for score playback.

This module defines the Event data structure used by the SimpleScorePlayer.

### Classes

| [`Event`](#antescofo.wip.events.Event)(type, duration, data[, actions])   | A musical event in a score.   |
|-------------------------------------------------------------------------------------------|-------------------------------|

### *class* antescofo.wip.events.Event(type, duration, data, actions=list())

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
