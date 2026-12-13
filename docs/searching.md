# Searching

## Text search

--8<-- "README.md:search"

A string holds all the matching lines of one file. What is in front of a line depends on the arguments:

| Call | A matching line |
|---|---|
| `search(["def"], paths=["src"])` | `src/a.py:def a():` |
| `line_number=True` | `src/a.py:1:def a():` |
| `heading=True` | `def a():`, after a line with the path |
| `paths=["src/a.py"]`, a single file | `def a():` |

`before_context` and `after_context` add the lines around a match, with `-` instead of `:`. `json=True`
gives the messages of `rg --json`, one per line. These defaults don't depend on whether the program runs
in a terminal.

## Structured search

--8<-- "README.md:structured"

`start` and `end` of a submatch are byte offsets in the UTF-8 text, so slice `line_text.encode()` with them
if a line may contain non-ASCII characters.

## What is searched

- `patterns` are [Rust regular expressions](https://docs.rs/regex/latest/regex/#syntax); a line matches if
  any of them does. To search for plain text, use `re.escape()`.
- Without `paths`, the current directory. A path that doesn't exist is skipped without an error.
- Files excluded by `.gitignore` are left out unless `no_ignore=True`, hidden ones unless `hidden=True`.
- Matching is case-sensitive, unless `case_sensitive=False` or, for a pattern without uppercase letters,
  `smart_case=True`.
- A pattern only matches within one line. `multiline=True` lets it span lines; without it, a `\n` in a
  pattern raises `ValueError`.
- The order of the results changes from call to call unless `sort` is given. Sorting turns off the parallel
  search.
