from main import LINE


def test_gate():
    assert 1 <= len(LINE) <= 180
    assert len(LINE.encode("utf-8")) == len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("phone.")
    assert "By 2027" in LINE and "humans" in LINE
    assert LINE.count(".") == 1
    assert len(LINE.split()) >= 20
    assert "vaccine app" in LINE
    assert "signed by a key" in LINE
    assert "verify by phone" in LINE


if __name__ == "__main__":
    test_gate()
    print(f"PASS chars={len(LINE)} bytes={len(LINE.encode())}")
