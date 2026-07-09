# mytoolkit/text.py
from pathlib import Path

def load_template(relative_path: str) -> str:
    path = Path.cwd() / relative_path
    if not path.exists():
        raise FileNotFoundError(f"Template not found at '{path}' (resolved from cwd '{Path.cwd()}')")
    return path.read_text(encoding="utf-8")

def insert_vars(template: str, variables: dict) -> str:
    for key, value in variables.items():
        template = template.replace(
            f"{{{{{key}}}}}",
            "–" if value is None else str(value),
        )
    return template