# antescofo.types

Data type mappings between Python and Antescofo.

Antescofo supports several data types:

- Integers (32-bit or 64-bit)
- Floats (32-bit or 64-bit doubles)
- Strings
- Tabs (arrays/lists)
- Maps (dictionaries)

### Functions

| [`from_osc_value`](#antescofo.types.from_osc_value)(value)   | Convert an OSC value to a Python value.            |
|--------------------------------------------------------------------------|----------------------------------------------------|
| [`to_osc_value`](#antescofo.types.to_osc_value)(value)     | Convert a Python value to an OSC-compatible value. |

### Classes

| [`Map`](#antescofo.types.Map)([data])   | Represents an Antescofo map (associative array/dictionary).   |
|----------------------------------------------------------------|---------------------------------------------------------------|
| [`Tab`](#antescofo.types.Tab)([values]) | Represents an Antescofo tab (array/list).                     |

### *class* antescofo.types.Map(data=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an Antescofo map (associative array/dictionary).

Maps are collections of key-value pairs.

#### *classmethod* from_dict(dct)

Create a Map from a Python dictionary.

* **Return type:**
  [`Map`](#antescofo.types.Map)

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
  [`Tab`](#antescofo.types.Tab)

#### to_list()

Convert to a Python list.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### antescofo.types.from_osc_value(value)

Convert an OSC value to a Python value.

* **Parameters:**
  **value** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any)) – OSC value to convert
* **Return type:**
  [`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](#antescofo.types.Tab), [`Map`](#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]
* **Returns:**
  Python value

### antescofo.types.to_osc_value(value)

Convert a Python value to an OSC-compatible value.

* **Parameters:**
  **value** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`int`](https://docs.python.org/3/builtins/functions.html#int), [`float`](https://docs.python.org/3/builtins/functions.html#float), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tab`](#antescofo.types.Tab), [`Map`](#antescofo.types.Map), [`List`](https://docs.python.org/3/library/typing.html#typing.List), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Python value to convert
* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)
* **Returns:**
  OSC-compatible value
