from pathlib import Path

LINE = "By 2027 humans ship better everyday apps because the vaccine app shipped an update signed by a key nobody on staff recognizes, and the nurses still verify by phone."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("phone.") and LINE.count(".") == 1
    assert "signed by a key" in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
