"""Write the one-line sick-day excuse for make.fun."""

import os
from pathlib import Path


EXCUSE = (
    "I can't come in. I've pulled my groin trying to stop a grape rolling "
    "under the fridge. The grape made it."
)


def validate_excuse(line: str) -> None:
    if not line.strip():
        raise ValueError("The excuse must not be blank.")
    if len(line) > 160:
        raise ValueError("The excuse must be at most 160 characters.")
    if line.splitlines() != [line]:
        raise ValueError("The excuse must be a single line.")


def main() -> None:
    validate_excuse(EXCUSE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((EXCUSE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
