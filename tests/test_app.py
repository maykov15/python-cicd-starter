"""Tests for the Hello World application."""

import pytest

from hello_app.app import APPLICATION_ERROR, SUCCESS, build_greeting, main


def test_build_greeting_uses_default_name() -> None:
    assert build_greeting() == "Hello World!"


def test_build_greeting_uses_supplied_name() -> None:
    assert build_greeting("Michael") == "Hello Michael!"


def test_build_greeting_strips_whitespace() -> None:
    assert build_greeting("  DevOps  ") == "Hello DevOps!"


def test_build_greeting_rejects_empty_name() -> None:
    with pytest.raises(ValueError, match="name must not be empty"):
        build_greeting("   ")


def test_main_prints_hello_world(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main()
    captured = capsys.readouterr()

    assert exit_code == SUCCESS
    assert captured.out.strip() == "Hello World!"
    assert exit_code != APPLICATION_ERROR
