# mytoolkit

Personal reusable utilities.

## Install

```bash
pip install git+https://github.com/yourusername/mytoolkit.git
```

## Usage

### `load_template(relative_path: str) -> str`

Reads a template file as text. The path is resolved relative to the **current working directory** — not the package location, not any fixed project root.

```python
from mytoolkit import load_template

template = load_template("assets/critical.html")
```

This means the caller must be run from wherever `relative_path` is relative to. If your process runs from `app/` and the file lives at `app/assets/critical.html`, pass `"assets/critical.html"` — not `"app/assets/critical.html"`.

Raises `FileNotFoundError` if the resolved path doesn't exist.

### `insert_vars(template: str, variables: dict) -> str`

Replaces `{{key}}` placeholders in a template string with values from `variables`. `None` values become `–`.

```python
from mytoolkit import insert_vars

message = insert_vars(
    template=template,
    variables={"name": "Danylo", "count": None},
)
```

## Requirements

Python >=3.9