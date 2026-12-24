# antescofo.exceptions

Custom exceptions for the Antescofo Python interface.

### Exceptions

| [`AntescofoException`](#antescofo.exceptions.AntescofoException)   | Base exception for all Antescofo-related errors.   |
|-----------------------------------------------------------------------|----------------------------------------------------|
| [`ConnectionError`](#antescofo.exceptions.ConnectionError)      | Raised when connection to Antescofo fails.         |
| [`InvalidMessageError`](#antescofo.exceptions.InvalidMessageError)  | Raised when an invalid OSC message is received.    |
| [`OSCError`](#antescofo.exceptions.OSCError)             | Raised when OSC communication fails.               |
| [`ScoreError`](#antescofo.exceptions.ScoreError)           | Raised when score file operations fail.            |
| [`TimeoutError`](#antescofo.exceptions.TimeoutError)         | Raised when an operation times out.                |

### *exception* antescofo.exceptions.AntescofoException

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

Base exception for all Antescofo-related errors.

### *exception* antescofo.exceptions.ConnectionError

Bases: [`AntescofoException`](#antescofo.exceptions.AntescofoException)

Raised when connection to Antescofo fails.

### *exception* antescofo.exceptions.InvalidMessageError

Bases: [`AntescofoException`](#antescofo.exceptions.AntescofoException)

Raised when an invalid OSC message is received.

### *exception* antescofo.exceptions.OSCError

Bases: [`AntescofoException`](#antescofo.exceptions.AntescofoException)

Raised when OSC communication fails.

### *exception* antescofo.exceptions.ScoreError

Bases: [`AntescofoException`](#antescofo.exceptions.AntescofoException)

Raised when score file operations fail.

### *exception* antescofo.exceptions.TimeoutError

Bases: [`AntescofoException`](#antescofo.exceptions.AntescofoException)

Raised when an operation times out.
