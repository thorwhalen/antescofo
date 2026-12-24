# antescofo.score

Antescofo score file handling.

Provides utilities for reading, writing, and manipulating Antescofo score files.

### Classes

| [`ScoreBuilder`](#antescofo.score.ScoreBuilder)()       | Builder pattern for constructing Antescofo scores programmatically.   |
|-----------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`ScoreFile`](#antescofo.score.ScoreFile)([content]) | Represents an Antescofo score file.                                   |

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
  [`ScoreBuilder`](#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### comment(text)

Add a comment.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Comment text
* **Return type:**
  [`ScoreBuilder`](#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### event(event_type, duration=None, attributes=None)

Add an event.

* **Parameters:**
  * **event_type** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event type
  * **duration** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`float`](https://docs.python.org/3/builtins/functions.html#float)]) – Duration
  * **attributes** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Attributes
* **Return type:**
  [`ScoreBuilder`](#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### get_score()

Get the built score.

* **Return type:**
  [`ScoreFile`](#antescofo.score.ScoreFile)
* **Returns:**
  The ScoreFile object

#### insert(filepath)

Insert a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### insert_once(filepath)

Insert a file once.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to insert
* **Return type:**
  [`ScoreBuilder`](#antescofo.score.ScoreBuilder)
* **Returns:**
  Self for chaining

#### raw(line)

Add a raw line.

* **Parameters:**
  **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Line to add
* **Return type:**
  [`ScoreBuilder`](#antescofo.score.ScoreBuilder)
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
  [`ScoreFile`](#antescofo.score.ScoreFile)
* **Returns:**
  ScoreFile object
* **Raises:**
  [**ScoreError**](antescofo.html.md#antescofo.ScoreError) – If the file cannot be read

#### save(filepath)

Save the score to a file.

* **Parameters:**
  **filepath** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]) – Path to save the score to
* **Raises:**
  [**ScoreError**](antescofo.html.md#antescofo.ScoreError) – If the file cannot be written
