# antescofo.events

Event handling system for Antescofo.

Provides a way to subscribe to and handle events from Antescofo,
such as beat position changes, tempo changes, action traces, etc.

### Classes

| [`ActionTraceEvent`](#antescofo.events.ActionTraceEvent)(action_name, trace_type, ...)   | Specialized event for action traces.                 |
|---------------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`Event`](#antescofo.events.Event)(event_type, data[, raw_address])           | Represents an event received from Antescofo.         |
| [`EventDispatcher`](#antescofo.events.EventDispatcher)()                                | Manages event subscriptions and dispatching.         |
| [`EventType`](#antescofo.events.EventType)(\*values)                              | Types of events that can be received from Antescofo. |

### *class* antescofo.events.ActionTraceEvent(action_name, trace_type, father_name, now, rnow, message, raw_address=None)

Bases: [`Event`](#antescofo.events.Event)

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
  **event** ([`Event`](#antescofo.events.Event)) – Event to dispatch
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### subscribe(event_type, handler)

Subscribe to an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](#antescofo.events.EventType)]) – Type of event to subscribe to, or None for all events
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Callback function to handle the event
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### unsubscribe(event_type, handler)

Unsubscribe from an event type.

* **Parameters:**
  * **event_type** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`EventType`](#antescofo.events.EventType)]) – Type of event to unsubscribe from, or None for global handlers
  * **handler** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Event`](#antescofo.events.Event)], [`None`](https://docs.python.org/3/builtins/constants.html#None)]) – Handler to remove
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* antescofo.events.EventType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of events that can be received from Antescofo.

#### *classmethod* from_message(message_type)

Get EventType from message type string.

* **Return type:**
  [`EventType`](#antescofo.events.EventType)
