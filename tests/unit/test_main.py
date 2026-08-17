import pytest

from templatepy.main import main


def test_main_runs(capsys: pytest.CaptureFixture[str]) -> None:
    """main() prints the greeting."""
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello from templatepy!\n"
