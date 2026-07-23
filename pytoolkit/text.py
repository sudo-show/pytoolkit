# mytoolkit/text.py
from pathlib import Path

def load_template(path) -> str:
    """Load a template. Relative paths resolve against the current
    working directory; absolute paths are used as-is."""
    path = Path(path)
    if not path.is_absolute():
        path = Path.cwd() / path
    if not path.exists():
        raise FileNotFoundError(f"Template not found at '{path}'.")
    return path.read_text(encoding="utf-8")

def insert_vars(template: str, variables: dict) -> str:
    for key, value in variables.items():
        template = template.replace(
            f"{{{{{key}}}}}",
            "–" if value is None else str(value),
        )
    return template