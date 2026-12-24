> built 2026-12-24 05:37 UTC from fa07e32 (main) · antescofo 0.1.4. Details: build_info.json

# index.html.md

# Antescofo Python Interface

A comprehensive Python library for communicating with and controlling [Antescofo](https://antescofo-doc.ircam.fr/), the score following and synchronous programming language for music developed at IRCAM.

## Features

- **OSC Communication**: Send and receive OSC messages to/from Antescofo instances
- **Transport Control**: Load scores, start/stop playback, control tempo, navigate events
- **Event System**: Subscribe to and handle events from Antescofo (tempo changes, beat positions, action traces, etc.)
- **Score Generation**: Programmatically create and manipulate Antescofo score files
- **Data Types**: Python representations of Antescofo data structures (Tabs, Maps)
- **Type-Safe**: Well-typed API with comprehensive error handling
- **Easy to Use**: Pythonic interface with context manager support

## Installation

### Prerequisites

**Important**: This Python library is a **client** that communicates with Antescofo. You must have Antescofo itself running before you can use this library.

You need one of the following:

- **Antescofo for Max/MSP**: The `antescofo~` external object in Max/MSP
- **Antescofo for PureData**: The `antescofo` external in PureData
- **Antescofo Standalone**: The standalone Antescofo application

Download Antescofo from [IRCAM Forum](https://forum.ircam.fr/projects/detail/antescofo/) or see the [official documentation](https://antescofo-doc.ircam.fr/).

### Installing the Python Client

#### From PyPI (when published)

```bash
pip install antescofo
```

#### From Source

```bash
git clone https://github.com/thorwhalen/antescofo.git
cd antescofo
pip install -e .
```

### Python Dependencies

- Python >= 3.10
- python-osc >= 1.8.0

### Verifying Your Setup

Before using this Python library:

1. **Start Antescofo** (Max/MSP, PureData, or standalone)
2. **Configure OSC ports** in Antescofo:
   - Default Antescofo receive port: 5678
   - Default Ascograph port: 6789 (for receiving events)
3. **Test the connection** with the Python client (see Quick Start below)

If you get connection errors, verify that:

- Antescofo is running
- The ports match between Antescofo and your Python code
- No firewall is blocking localhost connections

## Quick Start

### Basic Control

```python
from antescofo import AntescofoClient

# Create and connect to Antescofo
with AntescofoClient(host="localhost", port=5678) as client:
    # Load a score
    client.load_score("path/to/score.asco.txt")

    # Start playback
    client.start()

    # Set tempo
    client.set_tempo(120)

    # Wait for some time
    client.wait(5)

    # Stop playback
    client.stop()
```

### Event Listening

```python
from antescofo import AntescofoClient, EventType

# Create client with receive port to get events
client = AntescofoClient(
    host="localhost",
    port=5678,
    receive_port=9999,  # Port to receive events on
)


# Define event handlers
def on_tempo_change(event):
    print(f"Tempo changed to: {event.data}")


def on_beat_position(event):
    print(f"Beat position: {event.data}")


# Connect and subscribe
client.connect()
client.on(EventType.TEMPO, on_tempo_change)
client.on(EventType.BEAT_POSITION, on_beat_position)

# Start playback
client.start()

# Keep running to receive events
try:
    while True:
        client.wait(0.1)
except KeyboardInterrupt:
    client.stop()
    client.disconnect()
```

### Score Generation

```python
from antescofo import ScoreBuilder

# Build a score programmatically
builder = (
    ScoreBuilder()
    .comment("My Generated Score")
    .event("NOTE", 1.0, "C4 60")
    .action('print "Hello from C4"')
    .event("NOTE", 0.5, "D4 62")
    .action("$tempo := 120")
    .event("NOTE", 0.5, "E4 64")
    .action('print "Finished!"')
)

# Save to file
builder.save("generated_score.asco.txt")

# Or get the score object
score = builder.get_score()
print(score)
```

## Documentation

### AntescofoClient

The main interface for controlling Antescofo.

```python
client = AntescofoClient(
    host="localhost",  # Antescofo host
    port=5678,  # Port to send messages to
    receive_port=None,  # Port to receive events (optional)
    auto_connect=False,  # Auto-connect on initialization
)
```

#### Transport Control Methods

- `connect()` - Connect to Antescofo
- `disconnect()` - Disconnect from Antescofo
- `load_score(filepath)` - Load a score file
- `start()` - Start playback
- `stop()` - Stop playback
- `pause()` - Pause playback
- `resume()` - Resume paused playback
- `next_event()` - Skip to next event
- `prev_event()` - Go to previous event
- `set_tempo(bpm)` - Set tempo in BPM

#### Event Subscription

- `on(event_type, handler)` - Subscribe to events
- `off(event_type, handler)` - Unsubscribe from events

#### OSC Communication

- `send_osc(address, *args)` - Send OSC message
- `enable_osc_communication(enable=True)` - Enable/disable OSC
- `configure_ascograph(host, port)` - Configure Ascograph connection

### Event Types

Available event types:

- `EventType.STOP` - Playback stopped
- `EventType.BEAT_POSITION` - Beat position update
- `EventType.RNOW` - Relative time update
- `EventType.TEMPO` - Tempo change
- `EventType.PITCH` - Pitch detection
- `EventType.ACTION_TRACE` - Action execution trace
- `EventType.LOAD_SCORE` - Score loaded

### Data Types

#### Tab (Array/List)

```python
from antescofo import Tab

# Create a tab
tab = Tab([1, 2, 3, 4])

# Access elements
print(tab[0])  # 1

# Append
tab.append(5)

# Convert to/from list
lst = tab.to_list()
tab2 = Tab.from_list([10, 20, 30])
```

#### Map (Dictionary)

```python
from antescofo import Map

# Create a map
m = Map({"tempo": 120, "volume": 0.8})

# Access values
print(m["tempo"])  # 120

# Set values
m["pitch"] = 440

# Convert to/from dict
d = m.to_dict()
m2 = Map.from_dict({"key": "value"})
```

### Score Generation

#### ScoreFile

```python
from antescofo import ScoreFile

# Create a new score
score = ScoreFile()

# Add content
score.add_comment("My Score")
score.add_event("NOTE", 1.0, "C4 60")
score.add_action('print "Hello"')

# Insert other files
score.insert_file("library.asco.txt")
score.insert_file_once("utilities.asco.txt")

# Add conditionals
score.add_conditional("@arch_darwin", 'print "macOS"', 'print "Other OS"')

# Save
score.save("myscore.asco.txt")

# Load existing score
loaded = ScoreFile.load("existing.asco.txt")
```

#### ScoreBuilder

```python
from antescofo import ScoreBuilder

# Use builder pattern for fluent API
builder = (
    ScoreBuilder()
    .comment("Generated Score")
    .event("NOTE", 1.0, "C4 60")
    .action('print "Hello"')
    .insert("library.asco.txt")
    .raw("@global $x := 42")  # Add raw line
)

builder.save("output.asco.txt")
```

## Examples

See the `examples/` directory for complete examples:

- `basic_control.py` - Basic playback control
- `event_listening.py` - Event subscription and handling
- `score_generation.py` - Programmatic score creation

## Running Tests

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run with coverage
pytest --cov=antescofo --cov-report=html
```

## Architecture

The library is organized into several modules:

- `client.py` - High-level `AntescofoClient` interface
- `osc.py` - OSC communication layer using python-osc
- `events.py` - Event system and dispatcher
- `types.py` - Data type mappings (Tab, Map, etc.)
- `score.py` - Score file reading/writing/generation
- `constants.py` - Constants and message types
- `exceptions.py` - Custom exceptions

## Requirements

- **Antescofo**: You need a running Antescofo instance (Max/MSP external, PureData external, or standalone)
- **OSC Setup**: Configure Antescofo to communicate via OSC
  - Default Antescofo port: 5678
  - Default Ascograph port: 6789

## Antescofo Resources

- [Antescofo Documentation](https://antescofo-doc.ircam.fr/)
- [IRCAM Forum](https://forum.ircam.fr/projects/detail/antescofo/)
- [Function Library](https://antescofo-doc.ircam.fr/Library/Functions/00intro/)
- [OSC Protocol](https://antescofo-doc.ircam.fr/Reference/osc_internals/)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Authors

- Antescofo Python Interface Contributors

## Acknowledgments

- Antescofo was developed by Arshia Cont and the team at IRCAM
- This Python interface is an independent project to facilitate Python integration


# api.html.md

# API reference

| [`antescofo`](_autosummary/antescofo.html.md#module-antescofo)   | Antescofo Python Interface   |
|-------------------------------------------------------------------------------|------------------------------|


# _autosummary/antescofo.html.md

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

| [`to_osc_value`](_autosummary/antescofo.html.md#antescofo.to_osc_value)(value)              | Convert a Python value to an OSC-compatible value.   |
|-----------------------------------------------------------------------------------|------------------------------------------------------|
| [`from_osc_value`](_autosummary/antescofo.html.md#antescofo.from_osc_value)(value)            | Convert an OSC value to a Python value.              |
| [`init_config`](_autosummary/antescofo.html.md#antescofo.init_config)([force])             | Initialize user configuration with defaults.         |
| [`load_config`](_autosummary/antescofo.html.md#antescofo.load_config)([reload])            | Load user configuration.                             |
| [`save_config`](_autosummary/antescofo.html.md#antescofo.save_config)(config)              | Save configuration to file.                          |
| [`get_config_value`](_autosummary/antescofo.html.md#antescofo.get_config_value)(key[, default]) | Get a specific configuration value.                  |
| [`set_config_value`](_autosummary/antescofo.html.md#antescofo.set_config_value)(key, value)     | Set a specific configuration value and save.         |
| [`resolve_score_path`](_autosummary/antescofo.html.md#antescofo.resolve_score_path)(score_name)   | Resolve a score file path.                           |
| [`print_config`](_autosummary/antescofo.html.md#antescofo.print_config)()                   | Print the current configuration.                     |

### Classes

| [`AntescofoClient`](_autosummary/antescofo.html.md#antescofo.AntescofoClient)([host, port, receive_port, ...])   | High-level client for controlling an Antescofo instance.            |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`Event`](_autosummary/antescofo.html.md#antescofo.Event)(event_type, data[, raw_address])             | Represents an event received from Antescofo.                        |
| [`EventType`](_autosummary/antescofo.html.md#antescofo.EventType)(\*values)                                | Types of events that can be received from Antescofo.                |
| [`ActionTraceEvent`](_autosummary/antescofo.html.md#antescofo.ActionTraceEvent)(action_name, trace_type, ...)     | Specialized event for action traces.                                |
| [`EventDispatcher`](_autosummary/antescofo.html.md#antescofo.EventDispatcher)()                                  | Manages event subscriptions and dispatching.                        |
| [`OSCCommunicator`](_autosummary/antescofo.html.md#antescofo.OSCCommunicator)([host, send_port, receive_port])   | Handles OSC communication with Antescofo.                           |
| [`ScoreFile`](_autosummary/antescofo.html.md#antescofo.ScoreFile)([content])                               | Represents an Antescofo score file.                                 |
| [`ScoreBuilder`](_autosummary/antescofo.html.md#antescofo.ScoreBuilder)()                                     | Builder pattern for constructing Antescofo scores programmatically. |
| [`Tab`](_autosummary/antescofo.html.md#antescofo.Tab)([values])                                      | Represents an Antescofo tab (array/list).                           |
| [`Map`](_autosummary/antescofo.html.md#antescofo.Map)([data])                                        | Represents an Antescofo map (associative array/dictionary).         |

### Exceptions

| [`AntescofoException`](_autosummary/antescofo.html.md#antescofo.AntescofoException)   | Base exception for all Antescofo-related errors.   |
|-----------------------------------------------------------------------|----------------------------------------------------|
| [`ConnectionError`](_autosummary/antescofo.html.md#antescofo.ConnectionError)      | Raised when connection to Antescofo fails.         |
| [`OSCError`](_autosummary/antescofo.html.md#antescofo.OSCError)             | Raised when OSC communication fails.               |
| [`ScoreError`](_autosummary/antescofo.html.md#antescofo.ScoreError)           | Raised when score file operations fail.            |
| [`TimeoutError`](_autosummary/antescofo.html.md#antescofo.TimeoutError)         | Raised when an operation times out.                |
| [`InvalidMessageError`](_autosummary/antescofo.html.md#antescofo.InvalidMessageError)  | Raised when an invalid OSC message is received.    |

### *class* antescofo.ActionTraceEvent(action_name, trace_type, father_name, now, rnow, message, raw_address=None)

Bases: [`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)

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
  * **event_type** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove

#### on(event_type, handler)

Subscribe to events from Antescofo.

* **Parameters:**
  * **event_type** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Type of event to subscribe to (EventType enum or string),
    or None to subscribe to all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function that takes an Event object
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

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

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
  **event** ([`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)) – Event to dispatch
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### subscribe(event_type, handler)

Subscribe to an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle the event
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### unsubscribe(event_type, handler)

Unsubscribe from an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from, or None for global handlers
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* antescofo.EventType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of events that can be received from Antescofo.

#### *classmethod* from_message(message_type)

Get EventType from message type string.

* **Return type:**
  [`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)

### *exception* antescofo.InvalidMessageError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when an invalid OSC message is received.

### *class* antescofo.Map(data=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo map (associative array/dictionary).

Maps are collections of key-value pairs.

#### *classmethod* from_dict(dct)

Create a Map from a Python dictionary.

* **Return type:**
  [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map)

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
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle events

#### unsubscribe(event_type, handler)

Unsubscribe from events.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove

### *exception* antescofo.OSCError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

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
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### comment(text)

Add a comment.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### event(event_type, duration=None, attributes=None)

Add an event.

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event type
  * **duration** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]) – Duration
  * **attributes** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Attributes
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### get_score()

Get the built score.

* **Return type:**
  [`ScoreFile`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreFile)
* **Returns:**
  The ScoreFile object

#### insert(filepath)

Insert a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### insert_once(filepath)

Insert a file once.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### raw(line)

Add a raw line.

* **Parameters:**
  **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Line to add
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save to

### *exception* antescofo.ScoreError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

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
  [`ScoreFile`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreFile)
* **Returns:**
  ScoreFile object
* **Raises:**
  [**ScoreError**](_autosummary/antescofo.html.md#antescofo.ScoreError) – If the file cannot be read

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save the score to
* **Raises:**
  [**ScoreError**](_autosummary/antescofo.html.md#antescofo.ScoreError) – If the file cannot be written

### *class* antescofo.Tab(values=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo tab (array/list).

Tabs are ordered collections of values that can be of mixed types.

#### append(value)

Add a value to the end of the tab.

#### *classmethod* from_list(lst)

Create a Tab from a Python list.

* **Return type:**
  [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab)

#### to_list()

Convert to a Python list.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### *exception* antescofo.TimeoutError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when an operation times out.

### antescofo.from_osc_value(value)

Convert an OSC value to a Python value.

* **Parameters:**
  **value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – OSC value to convert
* **Return type:**
  [`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab), [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]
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
  **value** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab), [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Python value to convert
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)
* **Returns:**
  OSC-compatible value

### Modules

| [`client`](_autosummary/antescofo.client.html.md#module-antescofo.client)                                                     | High-level client interface for Antescofo.                             |
|-------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| [`constants`](_autosummary/antescofo.constants.html.md#module-antescofo.constants)                                               | Constants for Antescofo communication.                                 |
| [`events`](_autosummary/antescofo.events.html.md#module-antescofo.events)                                                     | Event handling system for Antescofo.                                   |
| [`exceptions`](_autosummary/antescofo.exceptions.html.md#module-antescofo.exceptions)                                             | Custom exceptions for the Antescofo Python interface.                  |
| [`osc`](_autosummary/antescofo.osc.html.md#module-antescofo.osc)                                                           | OSC (Open Sound Control) communication layer for Antescofo.            |
| [`score`](_autosummary/antescofo.score.html.md#module-antescofo.score)                                                       | Antescofo score file handling.                                         |
| [`simple_antescofo_score_generator`](_autosummary/antescofo.simple_antescofo_score_generator.html.md#module-antescofo.simple_antescofo_score_generator) | Utility script to generate a simple Antescofo score file for the demo. |
| [`types`](_autosummary/antescofo.types.html.md#module-antescofo.types)                                                       | Data type mappings between Python and Antescofo.                       |
| [`util`](_autosummary/antescofo.util.html.md#module-antescofo.util)                                                         | Configuration management and utilities for Antescofo.                  |
| [`wip`](_autosummary/antescofo.wip.html.md#module-antescofo.wip)                                                           | WIP (Work In Progress) - Python-native Antescofo alternative.          |


# _autosummary/antescofo.client.html.md

# antescofo.client

High-level client interface for Antescofo.

Provides a user-friendly API for controlling Antescofo instances.

### Classes

| [`AntescofoClient`](_autosummary/antescofo.client.html.md#antescofo.client.AntescofoClient)([host, port, receive_port, ...])   | High-level client for controlling an Antescofo instance.   |
|-----------------------------------------------------------------------------------------------------|------------------------------------------------------------|

### *class* antescofo.client.AntescofoClient(host='localhost', port=None, receive_port=None, auto_connect=False)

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
  * **event_type** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove

#### on(event_type, handler)

Subscribe to events from Antescofo.

* **Parameters:**
  * **event_type** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Type of event to subscribe to (EventType enum or string),
    or None to subscribe to all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function that takes an Event object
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


# _autosummary/antescofo.constants.html.md

# antescofo.constants

Constants for Antescofo communication.


# _autosummary/antescofo.events.html.md

# antescofo.events

Event handling system for Antescofo.

Provides a way to subscribe to and handle events from Antescofo,
such as beat position changes, tempo changes, action traces, etc.

### Classes

| [`ActionTraceEvent`](_autosummary/antescofo.events.html.md#antescofo.events.ActionTraceEvent)(action_name, trace_type, ...)   | Specialized event for action traces.                 |
|---------------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)(event_type, data[, raw_address])           | Represents an event received from Antescofo.         |
| [`EventDispatcher`](_autosummary/antescofo.events.html.md#antescofo.events.EventDispatcher)()                                | Manages event subscriptions and dispatching.         |
| [`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)(\*values)                              | Types of events that can be received from Antescofo. |

### *class* antescofo.events.ActionTraceEvent(action_name, trace_type, father_name, now, rnow, message, raw_address=None)

Bases: [`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)

Specialized event for action traces.

### *class* antescofo.events.Event(event_type, data, raw_address=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an event received from Antescofo.

### *class* antescofo.events.EventDispatcher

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
  **event** ([`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)) – Event to dispatch
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### subscribe(event_type, handler)

Subscribe to an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle the event
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### unsubscribe(event_type, handler)

Unsubscribe from an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from, or None for global handlers
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* antescofo.events.EventType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of events that can be received from Antescofo.

#### *classmethod* from_message(message_type)

Get EventType from message type string.

* **Return type:**
  [`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)


# _autosummary/antescofo.exceptions.html.md

# antescofo.exceptions

Custom exceptions for the Antescofo Python interface.

### Exceptions

| [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)   | Base exception for all Antescofo-related errors.   |
|-----------------------------------------------------------------------|----------------------------------------------------|
| [`ConnectionError`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.ConnectionError)      | Raised when connection to Antescofo fails.         |
| [`InvalidMessageError`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.InvalidMessageError)  | Raised when an invalid OSC message is received.    |
| [`OSCError`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.OSCError)             | Raised when OSC communication fails.               |
| [`ScoreError`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.ScoreError)           | Raised when score file operations fail.            |
| [`TimeoutError`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.TimeoutError)         | Raised when an operation times out.                |

### *exception* antescofo.exceptions.AntescofoException

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

Base exception for all Antescofo-related errors.

### *exception* antescofo.exceptions.ConnectionError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when connection to Antescofo fails.

### *exception* antescofo.exceptions.InvalidMessageError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when an invalid OSC message is received.

### *exception* antescofo.exceptions.OSCError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when OSC communication fails.

### *exception* antescofo.exceptions.ScoreError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when score file operations fail.

### *exception* antescofo.exceptions.TimeoutError

Bases: [`AntescofoException`](_autosummary/antescofo.exceptions.html.md#antescofo.exceptions.AntescofoException)

Raised when an operation times out.


# _autosummary/antescofo.osc.html.md

# antescofo.osc

OSC (Open Sound Control) communication layer for Antescofo.

Handles low-level OSC message sending and receiving using python-osc.

### Classes

| [`OSCCommunicator`](_autosummary/antescofo.osc.html.md#antescofo.osc.OSCCommunicator)([host, send_port, receive_port])   | Handles OSC communication with Antescofo.   |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------|

### *class* antescofo.osc.OSCCommunicator(host='localhost', send_port=5678, receive_port=None)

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
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle events

#### unsubscribe(event_type, handler)

Unsubscribe from events.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](_autosummary/antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](_autosummary/antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove


# _autosummary/antescofo.score.html.md

# antescofo.score

Antescofo score file handling.

Provides utilities for reading, writing, and manipulating Antescofo score files.

### Classes

| [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)()       | Builder pattern for constructing Antescofo scores programmatically.   |
|-----------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`ScoreFile`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreFile)([content]) | Represents an Antescofo score file.                                   |

### *class* antescofo.score.ScoreBuilder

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
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### comment(text)

Add a comment.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### event(event_type, duration=None, attributes=None)

Add an event.

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event type
  * **duration** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]) – Duration
  * **attributes** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Attributes
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### get_score()

Get the built score.

* **Return type:**
  [`ScoreFile`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreFile)
* **Returns:**
  The ScoreFile object

#### insert(filepath)

Insert a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### insert_once(filepath)

Insert a file once.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### raw(line)

Add a raw line.

* **Parameters:**
  **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Line to add
* **Return type:**
  [`ScoreBuilder`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save to

### *class* antescofo.score.ScoreFile(content='')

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
  [`ScoreFile`](_autosummary/antescofo.score.html.md#antescofo.score.ScoreFile)
* **Returns:**
  ScoreFile object
* **Raises:**
  [**ScoreError**](_autosummary/antescofo.html.md#antescofo.ScoreError) – If the file cannot be read

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save the score to
* **Raises:**
  [**ScoreError**](_autosummary/antescofo.html.md#antescofo.ScoreError) – If the file cannot be written


# _autosummary/antescofo.simple_antescofo_score_generator.html.md

# antescofo.simple_antescofo_score_generator

Utility script to generate a simple Antescofo score file for the demo.

The score defines two notes and three actions:

1. When NOTE_1 is detected (or time passes), send an OSC message to PD synth.
2. When NOTE_2 is detected, change the global tempo variable.
3. The PD patch will be listening for ‘/synth/play’ and react accordingly.

### Functions

| [`generate_score`](_autosummary/antescofo.simple_antescofo_score_generator.html.md#antescofo.simple_antescofo_score_generator.generate_score)()   | Generates a simple, playable Antescofo score.   |
|---------------------------------------------------------------------|-------------------------------------------------|

### antescofo.simple_antescofo_score_generator.generate_score()

Generates a simple, playable Antescofo score.


# _autosummary/antescofo.types.html.md

# antescofo.types

Data type mappings between Python and Antescofo.

Antescofo supports several data types:

- Integers (32-bit or 64-bit)
- Floats (32-bit or 64-bit doubles)
- Strings
- Tabs (arrays/lists)
- Maps (dictionaries)

### Functions

| [`from_osc_value`](_autosummary/antescofo.types.html.md#antescofo.types.from_osc_value)(value)   | Convert an OSC value to a Python value.            |
|--------------------------------------------------------------------------|----------------------------------------------------|
| [`to_osc_value`](_autosummary/antescofo.types.html.md#antescofo.types.to_osc_value)(value)     | Convert a Python value to an OSC-compatible value. |

### Classes

| [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map)([data])   | Represents an Antescofo map (associative array/dictionary).   |
|----------------------------------------------------------------|---------------------------------------------------------------|
| [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab)([values]) | Represents an Antescofo tab (array/list).                     |

### *class* antescofo.types.Map(data=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo map (associative array/dictionary).

Maps are collections of key-value pairs.

#### *classmethod* from_dict(dct)

Create a Map from a Python dictionary.

* **Return type:**
  [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map)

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

### *class* antescofo.types.Tab(values=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo tab (array/list).

Tabs are ordered collections of values that can be of mixed types.

#### append(value)

Add a value to the end of the tab.

#### *classmethod* from_list(lst)

Create a Tab from a Python list.

* **Return type:**
  [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab)

#### to_list()

Convert to a Python list.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### antescofo.types.from_osc_value(value)

Convert an OSC value to a Python value.

* **Parameters:**
  **value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – OSC value to convert
* **Return type:**
  [`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab), [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]
* **Returns:**
  Python value

### antescofo.types.to_osc_value(value)

Convert a Python value to an OSC-compatible value.

* **Parameters:**
  **value** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](_autosummary/antescofo.types.html.md#antescofo.types.Tab), [`Map`](_autosummary/antescofo.types.html.md#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Python value to convert
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)
* **Returns:**
  OSC-compatible value


# _autosummary/antescofo.util.html.md

# antescofo.util

Configuration management and utilities for Antescofo.

Handles user config files in ~/.config/antescofo and provides path resolution.

### Functions

| [`ensure_config_dir`](_autosummary/antescofo.util.html.md#antescofo.util.ensure_config_dir)()              | Ensure the configuration directory exists.   |
|-----------------------------------------------------------------------------------|----------------------------------------------|
| [`get_config_value`](_autosummary/antescofo.util.html.md#antescofo.util.get_config_value)(key[, default]) | Get a specific configuration value.          |
| [`get_pd_patch_path`](_autosummary/antescofo.util.html.md#antescofo.util.get_pd_patch_path)()              | Get the path to the PD synth patch.          |
| [`init_config`](_autosummary/antescofo.util.html.md#antescofo.util.init_config)([force])             | Initialize user configuration with defaults. |
| [`load_config`](_autosummary/antescofo.util.html.md#antescofo.util.load_config)([reload])            | Load user configuration.                     |
| [`print_config`](_autosummary/antescofo.util.html.md#antescofo.util.print_config)()                   | Print the current configuration.             |
| [`resolve_score_path`](_autosummary/antescofo.util.html.md#antescofo.util.resolve_score_path)(score_name)   | Resolve a score file path.                   |
| [`save_config`](_autosummary/antescofo.util.html.md#antescofo.util.save_config)(config)              | Save configuration to file.                  |
| [`set_config_value`](_autosummary/antescofo.util.html.md#antescofo.util.set_config_value)(key, value)     | Set a specific configuration value and save. |

### antescofo.util.ensure_config_dir()

Ensure the configuration directory exists.

* **Return type:**
  [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)
* **Returns:**
  Path to the configuration directory

### antescofo.util.get_config_value(key, default=None)

Get a specific configuration value.

* **Parameters:**
  * **key** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Configuration key
  * **default** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Default value if key not found
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)
* **Returns:**
  Configuration value

### antescofo.util.get_pd_patch_path()

Get the path to the PD synth patch.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]
* **Returns:**
  The configured path, or else the patch that comes with the package
  (None if there is none)

### antescofo.util.init_config(force=False)

Initialize user configuration with defaults.

Creates ~/.config/antescofo/config.json with default settings.

* **Parameters:**
  **force** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, overwrite existing config
* **Return type:**
  [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)
* **Returns:**
  Path to the config file

### antescofo.util.load_config(reload=False)

Load user configuration.

* **Parameters:**
  **reload** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, bypass cache and reload from disk
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]
* **Returns:**
  Configuration dictionary

### antescofo.util.print_config()

Print the current configuration.

### antescofo.util.resolve_score_path(score_name)

Resolve a score file path.

If score_name is relative, looks in the default score directory.
If absolute, uses as-is.

* **Parameters:**
  **score_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Score filename or path
* **Return type:**
  [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)
* **Returns:**
  Resolved absolute path

### antescofo.util.save_config(config)

Save configuration to file.

* **Parameters:**
  **config** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]) – Configuration dictionary to save

### antescofo.util.set_config_value(key, value)

Set a specific configuration value and save.

* **Parameters:**
  * **key** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Configuration key
  * **value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – Value to set


# _autosummary/antescofo.wip.html.md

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

| [`play_with_audio`](_autosummary/antescofo.wip.html.md#antescofo.wip.play_with_audio)(score, \*[, tempo, ...])      | Play score with simple synthesized audio.   |
|------------------------------------------------------------------------------------------------|---------------------------------------------|
| [`play_with_midi`](_autosummary/antescofo.wip.html.md#antescofo.wip.play_with_midi)(score, \*[, tempo, port_name]) | Play score using MIDI output.               |
| [`create_custom_player`](_autosummary/antescofo.wip.html.md#antescofo.wip.create_custom_player)(score, \*[, tempo, ...]) | Create a player with custom callbacks.      |

### Classes

| [`Event`](_autosummary/antescofo.wip.html.md#antescofo.wip.Event)(type, duration, data[, actions])     | A musical event in a score.                                   |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| [`SimpleScorePlayer`](_autosummary/antescofo.wip.html.md#antescofo.wip.SimpleScorePlayer)(score, \*[, tempo, ...]) | Play Antescofo-style scores using Python callbacks.           |
| [`PlayableScoreBuilder`](_autosummary/antescofo.wip.html.md#antescofo.wip.PlayableScoreBuilder)()                     | Build Antescofo scores that can be played directly in Python. |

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
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### build()

Build and return the list of Event objects for playback.

Finalizes the score and returns Event objects ready for SimpleScorePlayer.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]
* **Returns:**
  List of Event objects

#### comment(text)

Add a comment line.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text (will be prefixed with ‘;’)
* **Return type:**
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### event(event_type, duration, data)

Add an event (note, chord, etc.).

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Type of event (e.g., “NOTE”, “CHORD”)
  * **duration** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Duration in beats
  * **data** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event data (e.g., “C4 60” for MIDI note)
* **Return type:**
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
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
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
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
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)] – Tuples of (absolute_time_seconds, event)
* **Return type:**
  [*Iterator*](https://docs.python.org/3/library/typing.html#typing.Iterator)[[*tuple*](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[*float*](https://docs.python.org/3/builtins/functions.html#float), [*Event*](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]]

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
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
  * **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Playback tempo in BPM
  * **on_note** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[`callable`]) – Callback for note events (receives Event object)
  * **on_action** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[`callable`]) – Callback for actions (receives action string)
* **Return type:**
  [`SimpleScorePlayer`](_autosummary/antescofo.wip.player.html.md#antescofo.wip.player.SimpleScorePlayer)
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
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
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
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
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

| [`audio`](_autosummary/antescofo.wip.audio.html.md#module-antescofo.wip.audio)     | Audio playback backends for SimpleScorePlayer.                         |
|---------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| [`builder`](_autosummary/antescofo.wip.builder.html.md#module-antescofo.wip.builder) | Score builder for creating playable scores.                            |
| [`events`](_autosummary/antescofo.wip.events.html.md#module-antescofo.wip.events)   | Event representation for score playback.                               |
| [`player`](_autosummary/antescofo.wip.player.html.md#module-antescofo.wip.player)   | Simple score player - Python-native alternative to Antescofo playback. |


# _autosummary/antescofo.wip.audio.html.md

# antescofo.wip.audio

Audio playback backends for SimpleScorePlayer.

This module provides various audio output options:

- MIDI output
- Synthesized audio (sine waves)
- External synthesis hooks

Each function creates a SimpleScorePlayer configured with the appropriate callbacks.

### Functions

| [`create_custom_player`](_autosummary/antescofo.wip.audio.html.md#antescofo.wip.audio.create_custom_player)(score, \*[, tempo, ...])   | Create a player with custom callbacks.    |
|--------------------------------------------------------------------------------------------------|-------------------------------------------|
| [`play_with_audio`](_autosummary/antescofo.wip.audio.html.md#antescofo.wip.audio.play_with_audio)(score, \*[, tempo, ...])        | Play score with simple synthesized audio. |
| [`play_with_midi`](_autosummary/antescofo.wip.audio.html.md#antescofo.wip.audio.play_with_midi)(score, \*[, tempo, port_name])   | Play score using MIDI output.             |

### antescofo.wip.audio.create_custom_player(score, `*`, tempo=120, on_note=None, on_action=None)

Create a player with custom callbacks.

Use this to integrate with your own synthesis or control systems.

* **Parameters:**
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
  * **tempo** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Playback tempo in BPM
  * **on_note** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[`callable`]) – Callback for note events (receives Event object)
  * **on_action** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[`callable`]) – Callback for actions (receives action string)
* **Return type:**
  [`SimpleScorePlayer`](_autosummary/antescofo.wip.player.html.md#antescofo.wip.player.SimpleScorePlayer)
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
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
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
  * **score** ([`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]) – Iterable of Event objects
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


# _autosummary/antescofo.wip.builder.html.md

# antescofo.wip.builder

Score builder for creating playable scores.

This module provides an enhanced ScoreBuilder that works with both:

- The original Antescofo text format (for OSC client)
- The SimpleScorePlayer (for direct Python playback)

### Classes

| [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)()   | Build Antescofo scores that can be played directly in Python.   |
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
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### build()

Build and return the list of Event objects for playback.

Finalizes the score and returns Event objects ready for SimpleScorePlayer.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]
* **Returns:**
  List of Event objects

#### comment(text)

Add a comment line.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text (will be prefixed with ‘;’)
* **Return type:**
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### event(event_type, duration, data)

Add an event (note, chord, etc.).

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Type of event (e.g., “NOTE”, “CHORD”)
  * **duration** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Duration in beats
  * **data** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event data (e.g., “C4 60” for MIDI note)
* **Return type:**
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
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
  [`PlayableScoreBuilder`](_autosummary/antescofo.wip.builder.html.md#antescofo.wip.builder.PlayableScoreBuilder)
* **Returns:**
  Self for method chaining

#### save(filepath)

Save score to Antescofo text file.

* **Parameters:**
  **filepath** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)) – Path to save the .asco.txt file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)


# _autosummary/antescofo.wip.events.html.md

# antescofo.wip.events

Event representation for score playback.

This module defines the Event data structure used by the SimpleScorePlayer.

### Classes

| [`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)(type, duration, data[, actions])   | A musical event in a score.   |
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


# _autosummary/antescofo.wip.player.html.md

# antescofo.wip.player

Simple score player - Python-native alternative to Antescofo playback.

This module provides a lightweight score playback engine that doesn’t require
Max/MSP, PureData, or external Antescofo installation. It focuses on timing
and event triggering, delegating sound synthesis to callbacks.

### Classes

| [`SimpleScorePlayer`](_autosummary/antescofo.wip.player.html.md#antescofo.wip.player.SimpleScorePlayer)(score, \*[, tempo, ...])   | Play Antescofo-style scores using Python callbacks.   |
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
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`Event`](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)] – Tuples of (absolute_time_seconds, event)
* **Return type:**
  [*Iterator*](https://docs.python.org/3/library/typing.html#typing.Iterator)[[*tuple*](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[*float*](https://docs.python.org/3/builtins/functions.html#float), [*Event*](_autosummary/antescofo.wip.events.html.md#antescofo.wip.events.Event)]]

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


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-24 05:37 UTC** from commit fa07e32 on branch main, for **antescofo 0.1.4** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | fa07e32f3c5e2aac3898e5bcc6d8280e367b8dbb |
| Branch              | main                                     |
| Tags at this commit | 0.1.4                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/antescofo  |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/antescofo                                                          |
| Run          | 51519077596                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 7c3fe178d432522e202abb50e91d649b974b6159 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #5a5e00                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.1.4, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/antescofo && cd antescofo
git checkout fa07e32f3c5e2aac3898e5bcc6d8280e367b8dbb
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


