# Listing files

--8<-- "README.md:files"

The dict returned by `files_with_info()` has no particular order, with `sort` too.

## Which files

- `paths` are folders (default: the current one). A single file given as a path is not listed.
- Files excluded by `.gitignore` are left out unless `no_ignore=True`, hidden ones unless `hidden=True`.
- `globs` work as in `rg -g`: only files matching one of them are listed, and a leading `!` excludes instead.
  `glob_not` takes patterns to exclude without the `!`.
- Symbolic links are left out unless `follow=True`.
- Directories are left out unless `include_dirs=True`. `max_depth=1` lists only the files directly in `paths`.

## Which paths

Paths start with the given root: `files(["src"])` returns `src/a.py`. `absolute=True` makes them absolute, and
`relative_to="src"` removes that prefix: `a.py`. A path outside of `relative_to` is returned unchanged.
