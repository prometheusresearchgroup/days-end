"""Text harness parses DOS lines into engine JSON. Not a fifth surface."""

from days_end.text import parse_line, render


def test_look_is_state():
    assert parse_line("look") == {"cmd": "state"}
    assert parse_line("") == {"cmd": "state"}


def test_hatch_and_home():
    assert parse_line("hatch") == {"cmd": "open_hatch"}
    assert parse_line("home") == {"cmd": "close_hatch"}


def test_forage_approaches():
    assert parse_line("forage") == {"cmd": "start_forage", "approach": "forage"}
    assert parse_line("forage silent") == {"cmd": "start_forage", "approach": "silent"}


def test_unknown_line_fails_closed():
    try:
        parse_line("buy power")
    except ValueError as err:
        assert "unknown" in str(err).lower()
    else:
        raise AssertionError("unknown line must fail")


def test_render_is_plain_text_not_a_tutorial():
    from days_end.session import new_session

    text = render(new_session())
    assert "Hole-1" in text
    assert "bunker_schematic" in text
    assert "use light" not in text.lower()
    assert "wizard" not in text.lower()
