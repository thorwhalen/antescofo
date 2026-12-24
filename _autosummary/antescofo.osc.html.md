# antescofo.osc

OSC (Open Sound Control) communication layer for Antescofo.

Handles low-level OSC message sending and receiving using python-osc.

### Classes

| [`OSCCommunicator`](#antescofo.osc.OSCCommunicator)([host, send_port, receive_port])   | Handles OSC communication with Antescofo.   |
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
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle events

#### unsubscribe(event_type, handler)

Unsubscribe from events.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](antescofo.events.html.md#antescofo.events.EventType)]) – Type of event to unsubscribe from
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](antescofo.events.html.md#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove
