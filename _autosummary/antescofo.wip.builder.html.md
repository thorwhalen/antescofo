# antescofo.wip.builder

Score builder for creating playable scores.

This module provides an enhanced ScoreBuilder that works with both:

- The original Antescofo text format (for OSC client)
- The SimpleScorePlayer (for direct Python playback)

### Classes

| [`PlayableScoreBuilder`](#antescofo.wip.builder.PlayableScoreBuilder)()   | Build Antescofo scores that can be played directly in Python.   |
|---------------------------------------------------------------------------|-----------------------------------------------------------------|

### *class* antescofo.wip.builder.PlayableScoreBuilder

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
  [`PlayableScoreBuilder`](#antescofo.wip.builder.PlayableScoreBuilder)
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
  [`PlayableScoreBuilder`](#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### event(event_type, duration, data)

Add an event (note, chord, etc.).

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Type of event (e.g., “NOTE”, “CHORD”)
  * **duration** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Duration in beats
  * **data** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event data (e.g., “C4 60” for MIDI note)
* **Return type:**
  [`PlayableScoreBuilder`](#antescofo.wip.builder.PlayableScoreBuilder)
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
  [`PlayableScoreBuilder`](#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### save(filepath)

Save score to Antescofo text file.

* **Parameters:**
  **filepath** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)) – Path to save the .asco.txt file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)
