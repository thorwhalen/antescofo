# antescofo

Antescofo Python Interface

A Python library for communicating with and controlling Antescofo,
the score following and synchronous programming language for music.

Basic usage:

```pycon
>>> from antescofo import AntescofoClient
>>> client = AntescofoClient()
>>> client.connect()
>>> client.load_score("myscore.asco.txt")
>>> client.start()
```

For more examples, see the examples/ directory.

### Functions

| [`to_osc_value`](#antescofo.to_osc_value)(value)              | Convert a Python value to an OSC-compatible value.   |
|-----------------------------------------------------------------------------------|------------------------------------------------------|
| [`from_osc_value`](#antescofo.from_osc_value)(value)            | Convert an OSC value to a Python value.              |
| [`init_config`](#antescofo.init_config)([force])             | Initialize user configuration with defaults.         |
| [`load_config`](#antescofo.load_config)([reload])            | Load user configuration.                             |
| [`save_config`](#antescofo.save_config)(config)              | Save configuration to file.                          |
| [`get_config_value`](#antescofo.get_config_value)(key[, default]) | Get a specific configuration value.                  |
| [`set_config_value`](#antescofo.set_config_value)(key, value)     | Set a specific configuration value and save.         |
| [`resolve_score_path`](#antescofo.resolve_score_path)(score_name)   | Resolve a score file path.                           |
| [`print_config`](#antescofo.print_config)()                   | Print the current configuration.                     |

### Classes

| [`AntescofoClient`](#antescofo.AntescofoClient)([host, port, receive_port, ...])   | High-level client for controlling an Antescofo instance.            |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`Event`](#antescofo.Event)(event_type, data[, raw_address])             | Represents an event received from Antescofo.                        |
| [`EventType`](#antescofo.EventType)(\*values)                                | Types of events that can be received from Antescofo.                |
| [`ActionTraceEvent`](#antescofo.ActionTraceEvent)(action_name, trace_type, ...)     | Specialized event for action traces.                                |
| [`EventDispatcher`](#antescofo.EventDispatcher)()                                  | Manages event subscriptions and dispatching.                        |
| [`OSCCommunicator`](#antescofo.OSCCommunicator)([host, send_port, receive_port])   | Handles OSC communication with Antescofo.                           |
| [`ScoreFile`](#antescofo.ScoreFile)([content])                               | Represents an Antescofo score file.                                 |
| [`ScoreBuilder`](#antescofo.ScoreBuilder)()                                     | Builder pattern for constructing Antescofo scores programmatically. |
| [`Tab`](#antescofo.Tab)([values])                                      | Represents an Antescofo tab (array/list).                           |
| [`Map`](#antescofo.Map)([data])                                        | Represents an Antescofo map (associative array/dictionary).         |

### Exceptions

| [`AntescofoException`](#antescofo.AntescofoException)   | Base exception for all Antescofo-related errors.   |
|-----------------------------------------------------------------------|----------------------------------------------------|
| [`ConnectionError`](#antescofo.ConnectionError)      | Raised when connection to Antescofo fails.         |
| [`OSCError`](#antescofo.OSCError)             | Raised when OSC communication fails.               |
| [`ScoreError`](#antescofo.ScoreError)           | Raised when score file operations fail.            |
| [`TimeoutError`](#antescofo.TimeoutError)         | Raised when an operation times out.                |
| [`InvalidMessageError`](#antescofo.InvalidMessageError)  | Raised when an invalid OSC message is received.    |

### *class* antescofo.ActionTraceEvent(action_name, trace_type, father_name, now, rnow, message, raw_address=None)

Bases: [`Event`](antescofo.events.html.md#antescofo.events.Event)

Specialized event for action traces.

### *class* antescofo.AntescofoClient(host='localhost', port=None, receive_port=None, auto_connect=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

High-level client for controlling an Antescofo instance.

This class provides a Pythonic interface to Antescofo, allowing you to:

- Load and control score playback
- Send OSC messages
- Subscribe to events
- Control transport (start, stop, tempo, etc.)

### Example

```pycon
>>> client = AntescofoClient()
>>> client.connect()
>>> client.load_score("myscore.asco.txt")
>>> client.start()
>>> client.set_tempo(120)
>>> client.stop()
>>> client.disconnect()
```

Or use as a context manager:

```pycon
>>> with AntescofoClient() as client:
...     client.load_score("myscore.asco.txt")
...     client.start()
```

#### configure_ascograph(host='localhost', port=6789)

Configure Ascograph communication.

* **Parameters:**
  * **host** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Ascograph host
  * **port** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Ascograph port (default: 6789)

#### connect()

Establish connection to Antescofo.

Creates the OSC communicator and starts receiving if a receive port is configured.

#### disconnect()

Disconnect from Antescofo.

Stops receiving and cleans up resources.

#### enable_incoming_osc(enable=True)

Enable or disable incoming OSC messages.

* **Parameters:**
  **enable** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to enable (True) or disable (False)

#### enable_osc_communication(enable=True)

Enable or disable OSC communication with Ascograph/external systems.

* **Parameters:**
  **enable** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to enable (True) or disable (False)

#### load_score(filepath)

Load an Antescofo score file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to the score file (.asco.txt or similar)

#### next_event()

Skip to the next event in the score.

#### off(event_type, handler)

Unsubscribe from events.

* **Parameters:**
  * **event_type** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove

#### on(event_type, handler)

Subscribe to events from Antescofo.

* **Parameters:**
  * **event_type** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Type of event to subscribe to (EventType enum or string),
    or None to subscribe to all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function that takes an Event object
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the string is not the name of an event type

### Example

```pycon
>>> def on_tempo_change(event):
...     print(f"Tempo changed to: {event.data}")
>>> client.on(EventType.TEMPO, on_tempo_change)
>>> # or
>>> client.on("tempo", on_tempo_change)
```

#### pause()

Pause score playback.

#### prev_event()

Go back to the previous event in the score.

#### resume()

Resume paused playback.

#### send_osc(address, \*args)

Send an OSC message to Antescofo.

* **Parameters:**
  * **address** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – OSC address (will be prefixed with /antescofo/ if not present)
  * **\*args** – Message arguments

#### set_incoming_osc_port(port)

Set the port for incoming OSC messages.

* **Parameters:**
  **port** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Port number

#### set_tempo(tempo)

Set the tempo.

* **Parameters:**
  **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Tempo in BPM (beats per minute)

#### start()

Start score playback.

#### stop()

Stop score playback.

#### wait(seconds)

Wait for a specified number of seconds.

Useful for keeping a script alive while Antescofo is playing.

* **Parameters:**
  **seconds** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Number of seconds to wait

### *exception* antescofo.AntescofoException

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

Base exception for all Antescofo-related errors.

### *exception* antescofo.ConnectionError

Bases: [`AntescofoException`](antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when connection to Antescofo fails.

### *class* antescofo.Event(event_type, data, raw_address=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an event received from Antescofo.

### *class* antescofo.EventDispatcher

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Manages event subscriptions and dispatching.

Allows subscribing to specific event types and dispatching events
to registered handlers.

#### clear()

Clear all event handlers.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### dispatch(event)

Dispatch an event to all registered handlers.

* **Parameters:**
  **event** ([`Event`](antescofo.events.html.md#antescofo.events.Event)) – Event to dispatch
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### subscribe(event_type, handler)

Subscribe to an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle the event
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### unsubscribe(event_type, handler)

Unsubscribe from an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from, or None for global handlers
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* antescofo.EventType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of events that can be received from Antescofo.

#### *classmethod* from_message(message_type)

Get EventType from message type string.

* **Return type:**
  [`EventType`](antescofo.events.html.md#antescofo.events.EventType)

### *exception* antescofo.InvalidMessageError

Bases: [`AntescofoException`](antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when an invalid OSC message is received.

### *class* antescofo.Map(data=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo map (associative array/dictionary).

Maps are collections of key-value pairs.

#### *classmethod* from_dict(dct)

Create a Map from a Python dictionary.

* **Return type:**
  [`Map`](antescofo.types.html.md#antescofo.types.Map)

#### get(key, default=None)

Get a value by key with an optional default.

* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)

#### items()

Return key-value pairs.

#### keys()

Return the keys.

#### to_dict()

Convert to a Python dictionary.

* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

#### values()

Return the values.

### *class* antescofo.OSCCommunicator(host='localhost', send_port=5678, receive_port=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Handles OSC communication with Antescofo.

Manages sending messages to Antescofo and receiving messages from it.

#### close()

Close the communicator and clean up resources.

#### send(address, \*args)

Send an OSC message.

* **Parameters:**
  * **address** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – OSC address pattern (e.g., “/antescofo/tempo”)
  * **\*args** – Message arguments

#### send_raw(\*args)

Send raw arguments without an address (for internal Antescofo commands).

* **Parameters:**
  **\*args** – Message arguments (first arg typically the command name)

#### start_receiving()

Start the OSC server to receive messages.

#### stop_receiving()

Stop the OSC server.

#### subscribe(event_type, handler)

Subscribe to events.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle events

#### unsubscribe(event_type, handler)

Unsubscribe from events.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove

### *exception* antescofo.OSCError

Bases: [`AntescofoException`](antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when OSC communication fails.

### *class* antescofo.ScoreBuilder

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Builder pattern for constructing Antescofo scores programmatically.

### Example

```pycon
>>> builder = ScoreBuilder()
>>> builder.comment("My Score")
>>> builder.event("NOTE", 1.0, "C4 60")
>>> builder.action("print Hello")
>>> builder.save("myscore.asco.txt")
```

#### action(action)

Add an action.

* **Parameters:**
  **action** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Action code
* **Return type:**
  [`ScoreBuilder`](antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### comment(text)

Add a comment.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text
* **Return type:**
  [`ScoreBuilder`](antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### event(event_type, duration=None, attributes=None)

Add an event.

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event type
  * **duration** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]) – Duration
  * **attributes** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Attributes
* **Return type:**
  [`ScoreBuilder`](antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### get_score()

Get the built score.

* **Return type:**
  [`ScoreFile`](antescofo.score.html.md#antescofo.score.ScoreFile)
* **Returns:**
  The ScoreFile object

#### insert(filepath)

Insert a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### insert_once(filepath)

Insert a file once.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### raw(line)

Add a raw line.

* **Parameters:**
  **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Line to add
* **Return type:**
  [`ScoreBuilder`](antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save to

### *exception* antescofo.ScoreError

Bases: [`AntescofoException`](antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when score file operations fail.

### *class* antescofo.ScoreFile(content='')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo score file.

Provides methods to read, write, and manipulate score files.

#### add_action(action)

Add an action to the score.

* **Parameters:**
  **action** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Action code

#### add_comment(comment)

Add a comment line.

* **Parameters:**
  **comment** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text (will be prefixed with ;)

#### add_conditional(condition, if_block, else_block=None)

Add a conditional block.

* **Parameters:**
  * **condition** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Condition expression
  * **if_block** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Code to execute if condition is true
  * **else_block** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional code to execute if condition is false

#### add_event(event_type, duration=None, attributes=None)

Add an event to the score.

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Type of event (e.g., “NOTE”, “CHORD”)
  * **duration** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]) – Duration of the event
  * **attributes** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Additional attributes

#### append(line)

Append a line to the score.

* **Parameters:**
  **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Line to append

#### clear()

Clear the score content.

#### insert(index, line)

Insert a line at a specific position.

* **Parameters:**
  * **index** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Position to insert at
  * **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Line to insert

#### insert_file(filepath, quote_if_spaces=True)

Insert a @insert directive for another file.

* **Parameters:**
  * **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to the file to insert
  * **quote_if_spaces** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to quote the filepath if it contains spaces

#### insert_file_once(filepath, quote_if_spaces=True)

Insert a @insert_once directive for another file.

* **Parameters:**
  * **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to the file to insert
  * **quote_if_spaces** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to quote the filepath if it contains spaces

#### *classmethod* load(filepath)

Load a score file from disk.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to the score file
* **Return type:**
  [`ScoreFile`](antescofo.score.html.md#antescofo.score.ScoreFile)
* **Returns:**
  ScoreFile object
* **Raises:**
  [**ScoreError**](#antescofo.ScoreError) – If the file cannot be read

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save the score to
* **Raises:**
  [**ScoreError**](#antescofo.ScoreError) – If the file cannot be written

### *class* antescofo.Tab(values=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo tab (array/list).

Tabs are ordered collections of values that can be of mixed types.

#### append(value)

Add a value to the end of the tab.

#### *classmethod* from_list(lst)

Create a Tab from a Python list.

* **Return type:**
  [`Tab`](antescofo.types.html.md#antescofo.types.Tab)

#### to_list()

Convert to a Python list.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### *exception* antescofo.TimeoutError

Bases: [`AntescofoException`](antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when an operation times out.

### antescofo.from_osc_value(value)

Convert an OSC value to a Python value.

* **Parameters:**
  **value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – OSC value to convert
* **Return type:**
  [`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](antescofo.types.html.md#antescofo.types.Tab), [`Map`](antescofo.types.html.md#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]
* **Returns:**
  Python value

### antescofo.get_config_value(key, default=None)

Get a specific configuration value.

* **Parameters:**
  * **key** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Configuration key
  * **default** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Default value if key not found
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)
* **Returns:**
  Configuration value

### antescofo.init_config(force=False)

Initialize user configuration with defaults.

Creates ~/.config/antescofo/config.json with default settings.

* **Parameters:**
  **force** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, overwrite existing config
* **Return type:**
  [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)
* **Returns:**
  Path to the config file

### antescofo.load_config(reload=False)

Load user configuration.

* **Parameters:**
  **reload** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, bypass cache and reload from disk
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]
* **Returns:**
  Configuration dictionary

### antescofo.print_config()

Print the current configuration.

### antescofo.resolve_score_path(score_name)

Resolve a score file path.

If score_name is relative, looks in the default score directory.
If absolute, uses as-is.

* **Parameters:**
  **score_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Score filename or path
* **Return type:**
  [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)
* **Returns:**
  Resolved absolute path

### antescofo.save_config(config)

Save configuration to file.

* **Parameters:**
  **config** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]) – Configuration dictionary to save

### antescofo.set_config_value(key, value)

Set a specific configuration value and save.

* **Parameters:**
  * **key** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Configuration key
  * **value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Value to set

### antescofo.to_osc_value(value)

Convert a Python value to an OSC-compatible value.

* **Parameters:**
  **value** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](antescofo.types.html.md#antescofo.types.Tab), [`Map`](antescofo.types.html.md#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Python value to convert
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)
* **Returns:**
  OSC-compatible value

### Modules

| [`client`](antescofo.client.html.md#module-antescofo.client)                                                     | High-level client interface for Antescofo.                             |
|-------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| [`constants`](antescofo.constants.html.md#module-antescofo.constants)                                               | Constants for Antescofo communication.                                 |
| [`events`](antescofo.events.html.md#module-antescofo.events)                                                     | Event handling system for Antescofo.                                   |
| [`exceptions`](antescofo.exceptions.html.md#module-antescofo.exceptions)                                             | Custom exceptions for the Antescofo Python interface.                  |
| [`osc`](antescofo.osc.html.md#module-antescofo.osc)                                                           | OSC (Open Sound Control) communication layer for Antescofo.            |
| [`score`](antescofo.score.html.md#module-antescofo.score)                                                       | Antescofo score file handling.                                         |
| [`simple_antescofo_score_generator`](antescofo.simple_antescofo_score_generator.html.md#module-antescofo.simple_antescofo_score_generator) | Utility script to generate a simple Antescofo score file for the demo. |
| [`types`](antescofo.types.html.md#module-antescofo.types)                                                       | Data type mappings between Python and Antescofo.                       |
| [`util`](antescofo.util.html.md#module-antescofo.util)                                                         | Configuration management and utilities for Antescofo.                  |
| [`wip`](antescofo.wip.html.md#module-antescofo.wip)                                                           | WIP (Work In Progress) - Python-native Antescofo alternative.          |
