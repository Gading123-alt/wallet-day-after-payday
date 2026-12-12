import os
from pathlib import Path

LINE = (
    "You paid your mother the $200 promised in March, your sister's $143 "
    "graduation dinner on Saturday, and left me holding the $6.42 parking "
    "ticket from outside, the only family photo I get to keep."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
