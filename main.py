import os
from pathlib import Path

LINE = (
    "I survived payday with $18.40 — responsible, until you learn $17.99 "
    "renews Friday for a meditation app I only open to panic more calmly "
    "about money. The other 41¢ is my entire savings plan now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
