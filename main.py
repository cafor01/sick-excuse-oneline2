"""Write the one-line sick-day excuse for make.fun."""

import os
import unicodedata
from pathlib import Path


EXCUSE = (
    "I can't come in. I bent down to pet the dog, my back locked, "
    "and now I'm just the dog's height."
)


def validate_excuse(line: str) -> None:
    if not line.strip():
        raise ValueError("The excuse must not be blank.")
    if len(line) > 160:
        raise ValueError("The excuse must be at most 160 characters.")
    if line.splitlines() != [line]:
        raise ValueError("The excuse must be a single line.")
    if any(unicodedata.category(char) in {"Cc", "Cs"} for char in line):
        raise ValueError("The excuse must not contain controls or surrogate code points.")


def main() -> None:
    validate_excuse(EXCUSE)
    configured_output_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not configured_output_dir.strip():
        raise ValueError("OUTPUT_DIR must not be blank.")
    payload = (EXCUSE + "\n").encode("utf-8")
    output_dir = Path(configured_output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
