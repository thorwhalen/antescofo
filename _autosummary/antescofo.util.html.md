# antescofo.util

Configuration management and utilities for Antescofo.

Handles user config files in ~/.config/antescofo and provides path resolution.

### Functions

| [`ensure_config_dir`](#antescofo.util.ensure_config_dir)()              | Ensure the configuration directory exists.   |
|-----------------------------------------------------------------------------------|----------------------------------------------|
| [`get_config_value`](#antescofo.util.get_config_value)(key[, default]) | Get a specific configuration value.          |
| [`get_pd_patch_path`](#antescofo.util.get_pd_patch_path)()              | Get the path to the PD synth patch.          |
| [`init_config`](#antescofo.util.init_config)([force])             | Initialize user configuration with defaults. |
| [`load_config`](#antescofo.util.load_config)([reload])            | Load user configuration.                     |
| [`print_config`](#antescofo.util.print_config)()                   | Print the current configuration.             |
| [`resolve_score_path`](#antescofo.util.resolve_score_path)(score_name)   | Resolve a score file path.                   |
| [`save_config`](#antescofo.util.save_config)(config)              | Save configuration to file.                  |
| [`set_config_value`](#antescofo.util.set_config_value)(key, value)     | Set a specific configuration value and save. |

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
