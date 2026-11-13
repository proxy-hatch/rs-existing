import pytest

from rs_existing.cli import greet, main


def test_greet_names_the_person() -> None:
    assert greet('Ada') == 'Hello, Ada!'


def test_greet_tidies_the_name() -> None:
    assert greet('  ada   lovelace ') == 'Hello, Ada Lovelace!'


def test_main_prints_the_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(['Ada']) == 0
    assert capsys.readouterr().out == 'Hello, Ada!\n'


def test_main_greets_the_world_by_default(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out == 'Hello, World!\n'
