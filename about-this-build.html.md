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
