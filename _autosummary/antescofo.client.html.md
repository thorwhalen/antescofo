# antescofo.client

High-level client interface for Antescofo.

Provides a user-friendly API for controlling Antescofo instances.

### Classes

| [`AntescofoClient`](#antescofo.client.AntescofoClient)([host, port, receive_port, ...])   | High-level client for controlling an Antescofo instance.   |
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
