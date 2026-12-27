from main import LINE


def test_line_constraints():
    assert isinstance(LINE, str)
    assert 0 < len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE


if __name__ == "__main__":
    test_line_constraints()
    print(f"ok: {len(LINE)} chars, single line")
