# Bootstrap

Utilities for turning this starter template into a new project.

## Rename the project

Renames the `templatepy` package (directory, `pyproject.toml`, docs, and test
imports) to a name of your choosing:

```sh
uv run python .bootstrap/rename_project.py my_new_project
```

or 

```sh
make rename name=my_new_project
```

After running it:

1. Re-run `uv sync` to reinstall the package under its new name.
2. Update `description` in `pyproject.toml`.
3. Delete this `.bootstrap/` folder once you no longer need it.  This can done by running `make unbootstrap`.
