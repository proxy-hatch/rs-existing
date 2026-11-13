from greeting_tools import normalize_name


def test_normalize_name_collapses_whitespace_and_capitalises_each_word() -> None:
    assert normalize_name('  ada   lovelace ') == 'Ada Lovelace'
