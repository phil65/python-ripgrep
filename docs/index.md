# ripgrep-rs

ripgrep's search and file walking as a native Python extension: regex search and `.gitignore`-aware file
listing, without spawning an `rg` process.

```bash
pip install ripgrep-rs   # Python 3.12+; the import name is ripgrep_rs
```

```python
from ripgrep_rs import search_structured

for m in search_structured(["TODO"], paths=["src/"], globs=["*.py"]):
    print(f"{m.path}:{m.line_number}: {m.line_text}")
```

| Function | Returns |
|---|---|
| [`search()`](searching.md) | one string per file, formatted like ripgrep's output, or JSON Lines |
| [`search_structured()`](searching.md#structured-search) | a `SearchMatch` per matching line |
| [`files()`](files.md) | the paths that would be searched |
| [`files_with_info()`](files.md) | the same with size, times, permissions, … |

The [API reference](api.md) lists every parameter and attribute.

## Features

--8<-- "README.md:features"

## How it works

--8<-- "README.md:description"
